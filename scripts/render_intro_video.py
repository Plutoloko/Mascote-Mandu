import json
import math
import os
import subprocess
import sys
import wave
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig
import build_kaktu_extra_lottie as extra

WORK_DIR = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\intro_video"
PROJECT_DIR = r"C:\Users\Plutox\.gemini\antigravity\scratch\mascote_espinhos"
VIDEO_OUT = os.path.join(PROJECT_DIR, "apresentacao_mascote_kaktu.mp4")
QA_DIR = os.path.join(WORK_DIR, "qa_frames")
os.makedirs(QA_DIR, exist_ok=True)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

# Video specs: Full HD 16:9 @ 30 fps
W, H = 1920, 1080
FPS = 30
SR = 44100

# ==============================================================================
# 1. RE-ASSEMBLE TIGHT, SNAPPY MASTER AUDIO (trim trailing TTS silence!) + LIP-SYNC
# ==============================================================================
with open(os.path.join(WORK_DIR, "timeline.json"), "r", encoding="utf-8") as f:
    raw_meta = json.load(f)

# Split captions cleanly into 2 timed subtitle beats per scene for ultra-readable pacing!
SUB_BEATS = {
    "s1_intro": [
        (0.00, 0.48, "Oi, pessoal! Eu sou o novo mascote da Kaktu,"),
        (0.48, 1.00, "o aplicativo brasileiro feito pra quem ama plantas!"),
    ],
    "s2_origem": [
        (0.00, 0.34, "Eu sou um cacto Mandacaru, lá do Nordeste do Brasil!"),
        (0.34, 0.72, "Quando o Mandacaru floresce, traz esperança, vida e cuidado."),
        (0.72, 1.00, "É essa brasilidade que eu trago pro nosso app!"),
    ],
    "s3_cultivo": [
        (0.00, 0.45, "No dia a dia do cultivo, eu te lembro da hora de regar,"),
        (0.45, 1.00, "acompanho o diário das plantas e ajudo com a IA Waska!"),
    ],
    "s4_social": [
        (0.00, 0.48, "Na nossa rede social, eu celebro cada foto e cada brotinho novo,"),
        (0.48, 1.00, "mandando um coração especial pra comunidade no Brasil inteiro!"),
    ],
    "s5_shop": [
        (0.00, 0.46, "E no Kaktu Shop, eu te acompanho enquanto você descobre"),
        (0.46, 1.00, "viveiros, floriculturas e novas plantinhas pro seu cantinho!"),
    ],
    "s6_outro": [
        (0.00, 0.56, "Sou brasileiro, leve em Lottie e pronto pra florescer com vocês."),
        (0.56, 1.00, "Vamos juntos fazer a Kaktu crescer!"),
    ],
}

voice_chunks = []
scenes = []
cur_t = 0.0
for s in raw_meta["scenes"]:
    wav_path = os.path.join(WORK_DIR, f"{s['id']}.wav")
    with wave.open(wav_path, "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    nz = np.where(np.abs(pcm) > 0.012)[0]
    i0 = max(0, int(nz[0]) - int(0.06 * SR))
    i1 = min(len(pcm), int(nz[-1]) + int(0.14 * SR))
    pcm_trim = pcm[i0:i1]

    pb = 0.35 if s["id"] == "s1_intro" else 0.22
    pa = 1.05 if s["id"] == "s6_outro" else 0.35
    chunk = np.concatenate([
        np.zeros(int(pb * SR), dtype=np.float32),
        pcm_trim,
        np.zeros(int(pa * SR), dtype=np.float32),
    ])
    voice_chunks.append(chunk)
    dur = len(chunk) / SR
    scenes.append({
        **s,
        "t_start": cur_t,
        "t_end": cur_t + dur,
        "t_sp0": cur_t + pb,
        "t_sp1": cur_t + pb + len(pcm_trim) / SR,
        "dur": dur,
        "beats": SUB_BEATS[s["id"]],
    })
    cur_t += dur

voice_full = np.concatenate(voice_chunks)
voice_full = voice_full * (0.86 / (np.max(np.abs(voice_full)) + 1e-9))
total_dur = len(voice_full) / SR
N_FRAMES = int(round(total_dur * FPS))
print(f"Tight master timeline: {total_dur:.2f}s ({N_FRAMES} frames @ {FPS} fps)")

# Lip-sync envelope per frame
spf = SR / FPS
ls_raw = []
for fi in range(N_FRAMES):
    seg = voice_full[int(fi * spf):min(len(voice_full), int((fi + 1) * spf))]
    rms = float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0.0
    ls_raw.append(float(np.clip((rms - 0.025) / 0.135, 0.0, 1.0)))
lipsync = np.convolve(np.pad(ls_raw, 1, mode="edge"), [0.2, 0.6, 0.2], mode="valid")

# Regenerate acoustic Brazilian baião BGM matching exact tight duration
import generate_voiceover as gv
bgm = gv.make_brazilian_bgm(len(voice_full), SR)
mix = np.clip(voice_full * 0.96 + bgm * 0.65, -0.98, 0.98)
AUDIO_WAV = os.path.join(WORK_DIR, "master_tight.wav")
with wave.open(AUDIO_WAV, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((mix * 32767.0).astype(np.int16).tobytes())

# ==============================================================================
# 2. VECTOR SPRITE RASTERIZER (4x Supersampled -> Ultra-Crisp 512x512 RGBA Parts!)
# ==============================================================================
SS = 4  # 4x supersampling on 512x512 -> 2048x2048 then LANCZOS down to 512x512!

def hex_rgba(hx, alpha=255):
    hx = hx.lstrip("#")
    return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16), int(alpha))

def sample_bezier_path(bp, steps_per_seg=22):
    v, i, o, c = bp["v"], bp["i"], bp["o"], bp["c"]
    n = len(v)
    pts = []
    count = n if c else n - 1
    for k in range(count):
        nk = (k + 1) % n
        p0 = np.array(v[k], dtype=np.float64)
        p3 = np.array(v[nk], dtype=np.float64)
        p1 = p0 + np.array(o[k], dtype=np.float64)
        p2 = p3 + np.array(i[nk], dtype=np.float64)
        ts = np.linspace(0.0, 1.0, steps_per_seg, endpoint=(k == count - 1 and not c))
        for t in ts:
            mt = 1.0 - t
            pt = (mt**3)*p0 + 3*(mt**2)*t*p1 + 3*mt*(t**2)*p2 + (t**3)*p3
            pts.append((pt[0] * SS, pt[1] * SS))
    return pts

def draw_bp(draw, bp, fill=None, stroke=None, sw=0, opacity=255):
    pts = sample_bezier_path(bp)
    if fill is not None:
        draw.polygon(pts, fill=hex_rgba(fill, opacity))
    if stroke is not None and sw > 0:
        col = hex_rgba(stroke, opacity)
        w = max(1, int(round(sw * SS)))
        draw_pts = pts + [pts[0]] if bp["c"] else pts
        draw.line(draw_pts, fill=col, width=w, joint="curve")
        # Round caps for open strokes
        if not bp["c"]:
            r = w / 2.0
            for endp in (pts[0], pts[-1]):
                draw.ellipse([endp[0]-r, endp[1]-r, endp[0]+r, endp[1]+r], fill=col)

def render_sprite(draw_fn, size=512):
    hi = Image.new("RGBA", (size * SS, size * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(hi)
    draw_fn(d)
    img = hi.resize((size, size), Image.Resampling.LANCZOS)
    return np.array(img, dtype=np.uint8)  # RGBA

print("Pre-rendering 4x supersampled vector mascot sprites...")

# Core body (Pot + Cactus + Spines + Rim — NO face, NO daisy, NO arms/legs!)
def draw_core(d):
    draw_bp(d, rig.pot_soil_rim, fill=rig.C_POT, stroke=rig.C_INK, sw=5.0)
    draw_bp(d, rig.pot_soil, fill=rig.C_SOIL)
    draw_bp(d, rig.pot_body, fill=rig.C_POT)
    draw_bp(d, rig.pot_body_sh, fill=rig.C_POT_SH)
    draw_bp(d, rig.pot_body_hi, fill=rig.C_POT_HI, opacity=215)
    draw_bp(d, rig.pot_body, stroke=rig.C_INK, sw=5.0)
    for sp in rig.outer_spines:
        draw_bp(d, sp, fill=rig.C_INK)
    draw_bp(d, rig.cactus_left_arm, fill=rig.C_TEAL)
    draw_bp(d, rig.cactus_left_rib1, stroke=rig.C_RIB, sw=3.2)
    draw_bp(d, rig.cactus_left_rib2, stroke=rig.C_RIB, sw=3.2)
    draw_bp(d, rig.cactus_left_arm, stroke=rig.C_INK, sw=5.0)
    draw_bp(d, rig.cactus_body, fill=rig.C_TEAL)
    for rb in rig.body_ribs:
        draw_bp(d, rb, stroke=rig.C_RIB, sw=3.2)
    draw_bp(d, rig.cactus_body, stroke=rig.C_INK, sw=5.0)
    draw_bp(d, rig.cactus_right_arm, fill=rig.C_TEAL)
    draw_bp(d, rig.cactus_right_rib1, stroke=rig.C_RIB, sw=3.2)
    draw_bp(d, rig.cactus_right_rib2, stroke=rig.C_RIB, sw=3.2)
    draw_bp(d, rig.cactus_right_arm, stroke=rig.C_INK, sw=5.0)
    draw_bp(d, rig.pot_rim, fill=rig.C_POT)
    draw_bp(d, rig.pot_rim_hi_l, fill=rig.C_POT_HI, opacity=215)
    draw_bp(d, rig.pot_rim_hi_r, fill=rig.C_POT_HI, opacity=140)
    draw_bp(d, rig.pot_rim, stroke=rig.C_INK, sw=5.0)

SP_CORE = render_sprite(draw_core)

def draw_daisy(d):
    for pt in rig.daisy_petals:
        draw_bp(d, pt, stroke=rig.C_INK, sw=6.6)
    for pt in rig.daisy_petals:
        draw_bp(d, pt, fill=rig.C_WHITE)
    draw_bp(d, rig.daisy_center, fill=rig.C_YELLOW)
    for dt in rig.daisy_dots:
        draw_bp(d, dt, fill=rig.C_YELLOW_DOT)

SP_DAISY = render_sprite(draw_daisy)

SP_LEG_L = render_sprite(lambda d: (draw_bp(d, rig.leg_left_line, stroke=rig.C_INK, sw=6.2), draw_bp(d, rig.foot_left, fill=rig.C_INK)))
SP_LEG_R = render_sprite(lambda d: (draw_bp(d, rig.leg_right_line, stroke=rig.C_INK, sw=6.2), draw_bp(d, rig.foot_right, fill=rig.C_INK)))
SP_ARM_HIP_L = render_sprite(lambda d: draw_bp(d, rig.arm_left_hip, stroke=rig.C_INK, sw=6.0))
SP_ARM_WAVE_R = render_sprite(lambda d: (draw_bp(d, rig.arm_right_wave, stroke=rig.C_INK, sw=6.0), draw_bp(d, rig.hand_right_wave_palm, fill=rig.C_INK), draw_bp(d, rig.hand_right_wave_thumb, fill=rig.C_INK)))
SP_ARM_CHEER_L = render_sprite(lambda d: (draw_bp(d, rig.arm_left_cheer, stroke=rig.C_INK, sw=6.0), draw_bp(d, rig.hand_left_cheer_palm, fill=rig.C_INK), draw_bp(d, rig.hand_left_cheer_thumb, fill=rig.C_INK)))
SP_ARM_KPOP_R = render_sprite(lambda d: (
    draw_bp(d, extra.arm_right_kpop, stroke=rig.C_INK, sw=6.0),
    draw_bp(d, extra.kpop_palm, fill=rig.C_INK),
    draw_bp(d, extra.kpop_finger_r, fill=rig.C_INK),
    draw_bp(d, extra.kpop_finger_l, fill=rig.C_INK),
    draw_bp(d, extra.kpop_cross_line, stroke=rig.C_WHITE, sw=2.1, opacity=220),
))
SP_ARM_DROOP_L = render_sprite(lambda d: (draw_bp(d, extra.arm_left_droop, stroke=rig.C_INK, sw=6.0), draw_bp(d, extra.hand_left_droop_p, fill=rig.C_INK), draw_bp(d, extra.hand_left_droop_t, fill=rig.C_INK)))
SP_ARM_PLEAD_R = render_sprite(lambda d: (draw_bp(d, extra.arm_right_plead, stroke=rig.C_INK, sw=6.0), draw_bp(d, extra.hand_right_plead_p, fill=rig.C_INK), draw_bp(d, extra.hand_right_plead_t, fill=rig.C_INK)))

# Eyes (open neutral, happy ^ ^, blink, pleading sad)
SP_EYES_OPEN = render_sprite(lambda d: (
    draw_bp(d, rig.eye_l, fill=rig.C_INK), draw_bp(d, rig.eye_l_shine, fill=rig.C_WHITE),
    draw_bp(d, rig.eye_r, fill=rig.C_INK), draw_bp(d, rig.eye_r_shine, fill=rig.C_WHITE),
))
SP_EYES_HAPPY = render_sprite(lambda d: (
    draw_bp(d, rig.eye_l_happy, stroke=rig.C_INK, sw=4.6),
    draw_bp(d, rig.eye_r_happy, stroke=rig.C_INK, sw=4.6),
))
SP_EYES_BLINK = render_sprite(lambda d: (
    draw_bp(d, rig.path_from_cubics((215, 328), [((221, 331), (231, 331), (237, 328))], False), stroke=rig.C_INK, sw=4.2),
    draw_bp(d, rig.path_from_cubics((271, 328), [((277, 331), (287, 331), (293, 328))], False), stroke=rig.C_INK, sw=4.2),
))
SP_EYES_PLEAD = render_sprite(lambda d: (
    draw_bp(d, extra.brow_l_sad, stroke=rig.C_INK, sw=3.8),
    draw_bp(d, extra.brow_r_sad, stroke=rig.C_INK, sw=3.8),
    draw_bp(d, extra.eye_l_sad, fill=rig.C_INK), draw_bp(d, extra.eye_l_shine1, fill=rig.C_WHITE), draw_bp(d, extra.eye_l_shine2, fill=rig.C_WHITE),
    draw_bp(d, extra.eye_r_sad, fill=rig.C_INK), draw_bp(d, extra.eye_r_shine1, fill=rig.C_WHITE), draw_bp(d, extra.eye_r_shine2, fill=rig.C_WHITE),
))

# Lip-sync mouth sprites (4 openness levels + thirsty pant!)
SP_MOUTH_0 = render_sprite(lambda d: draw_bp(d, rig.mouth_smile, stroke=rig.C_INK, sw=4.6))
SP_MOUTH_1 = render_sprite(lambda d: (
    draw_bp(d, rig.ellipse_path(254, 349, 9.5, 5.5), fill=rig.C_INK),
    draw_bp(d, rig.ellipse_path(254, 352, 5.0, 2.2), fill=rig.C_TONGUE),
))
SP_MOUTH_2 = render_sprite(lambda d: (
    draw_bp(d, rig.mouth_open, fill=rig.C_INK, stroke=rig.C_INK, sw=2.6),
    draw_bp(d, rig.mouth_tongue, fill=rig.C_TONGUE),
))
mouth_wide = rig.path_from_cubics((238, 341), [((248, 340), (260, 340), (270, 341)), ((270, 363), (238, 363), (238, 341))], True)
tongue_wide = rig.path_from_cubics((245, 355), [((251, 350), (257, 350), (263, 355)), ((259, 362), (249, 362), (245, 355))], True)
SP_MOUTH_3 = render_sprite(lambda d: (
    draw_bp(d, mouth_wide, fill=rig.C_INK, stroke=rig.C_INK, sw=2.6),
    draw_bp(d, tongue_wide, fill=rig.C_TONGUE),
))
SP_MOUTH_PANT = render_sprite(lambda d: (
    draw_bp(d, extra.mouth_pant_bg, fill=rig.C_INK),
    draw_bp(d, extra.mouth_pant_tongue, fill=rig.C_TONGUE, stroke=rig.C_INK, sw=2.8),
    draw_bp(d, extra.tongue_crease, stroke=rig.C_INK, sw=2.2),
))

# Props (heart, water bubble, sweat drop, sparkles)
SP_HEART = render_sprite(lambda d: (
    draw_bp(d, extra.heart_main, fill=extra.C_HEART),
    draw_bp(d, extra.heart_shine, fill=extra.C_HEART_HI, opacity=210),
    draw_bp(d, extra.heart_main, stroke=rig.C_INK, sw=3.6),
))
SP_BUBBLE = render_sprite(lambda d: (
    draw_bp(d, extra.water_bubble, fill=rig.C_WHITE, stroke=rig.C_INK, sw=4.2),
    draw_bp(d, extra.water_drop_main, fill=extra.C_WATER),
    draw_bp(d, extra.water_drop_shine, fill=extra.C_WATER_HI, opacity=230),
    draw_bp(d, extra.water_drop_main, stroke=rig.C_INK, sw=3.4),
))
SP_SWEAT = render_sprite(lambda d: (
    draw_bp(d, extra.sweat_drop, fill=extra.C_SWEAT),
    draw_bp(d, extra.sweat_shine, fill=rig.C_WHITE, opacity=220),
    draw_bp(d, extra.sweat_drop, stroke=rig.C_INK, sw=2.4),
))
SP_SPARK_GOLD = render_sprite(lambda d: draw_bp(d, extra.sparkle_path(256, 256, 18.0, 5.0), fill=extra.C_SPARKLE))
SP_SPARK_CORAL = render_sprite(lambda d: draw_bp(d, extra.sparkle_path(256, 256, 14.0, 4.0), fill=extra.C_HEART_HI))

print("All vector sprites pre-rendered!")

# ==============================================================================
# 3. FAST AFFINE RGBA COMPOSITOR ON 512x512 MASCOT STAGE
# ==============================================================================
def affine_matrix_2d(ax, ay, px, py, rot_deg=0.0, sx=1.0, sy=1.0):
    rad = math.radians(rot_deg)
    c, s = math.cos(rad), math.sin(rad)
    # T(px, py) * R(rot) * S(sx, sy) * T(-ax, -ay)
    a00, a01 = c * sx, -s * sy
    a10, a11 = s * sx, c * sy
    tx = px - (a00 * ax + a01 * ay)
    ty = py - (a10 * ax + a11 * ay)
    return np.array([[a00, a01, tx], [a10, a11, ty]], dtype=np.float32)

def mat_mul(M1, M2):
    A = np.vstack([M1, [0, 0, 1]])
    B = np.vstack([M2, [0, 0, 1]])
    return (A @ B)[:2, :].astype(np.float32)

def blit_rgba(dst, src, M=None, alpha_mul=1.0):
    if alpha_mul <= 0.01:
        return
    if M is not None:
        w_src = cv2.warpAffine(src, M, (dst.shape[1], dst.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    else:
        w_src = src
    a = (w_src[:, :, 3:4].astype(np.float32) / 255.0) * alpha_mul
    dst_rgb = dst[:, :, :3].astype(np.float32)
    dst_a = dst[:, :, 3:4].astype(np.float32) / 255.0
    out_a = a + dst_a * (1.0 - a)
    out_rgb = (w_src[:, :, :3].astype(np.float32) * a + dst_rgb * dst_a * (1.0 - a)) / np.maximum(out_a, 1e-5)
    dst[:, :, :3] = np.clip(out_rgb, 0, 255).astype(np.uint8)
    dst[:, :, 3:4] = np.clip(out_a * 255.0, 0, 255).astype(np.uint8)

def pick_mouth(lip_val, thirsty=False):
    if lip_val < 0.14:
        return SP_MOUTH_PANT if thirsty else SP_MOUTH_0
    elif lip_val < 0.38:
        return SP_MOUTH_1
    elif lip_val < 0.68:
        return SP_MOUTH_2
    else:
        return SP_MOUTH_3

def render_mascot_frame(mood, t_local, lip_val):
    """Renders animated 512x512 RGBA mascot with real-time lip-sync!"""
    canv = np.zeros((512, 512, 4), dtype=np.uint8)

    # Periodic natural blink every ~3.2s
    blink_phase = t_local % 3.2
    is_blink = (2.85 <= blink_phase <= 3.00)

    if mood in ("wave", "mandacaru", "outro"):
        # Cheerful talking & waving!
        ph = t_local * 2.0 * math.pi / 2.0
        b_rot = 2.6 * math.sin(ph)
        b_sx = 1.0 - 0.015 * math.sin(ph)
        b_sy = 1.0 + 0.018 * math.sin(ph)
        M_body = affine_matrix_2d(254, 396, 254, 396, b_rot, b_sx, b_sy)

        # Ground shadow
        cv2.ellipse(canv, (256, 456), (78, 12), 0, 0, 360, (17, 22, 23, 30), -1, cv2.LINE_AA)
        blit_rgba(canv, SP_LEG_L)
        blit_rgba(canv, SP_LEG_R)

        # Arms
        blit_rgba(canv, SP_ARM_HIP_L, M_body)
        if mood == "mandacaru":
            # Warm presenting gesture (open waving slightly slower & prouder)
            arm_rot = 10.0 * math.sin(t_local * 5.0) - 4.0
        else:
            arm_rot = 15.0 * math.sin(t_local * 8.5)
        M_arm_r = mat_mul(M_body, affine_matrix_2d(328, 326, 328, 326, arm_rot))
        blit_rgba(canv, SP_ARM_WAVE_R, M_arm_r)

        # Core body
        blit_rgba(canv, SP_CORE, M_body)

        # Eyes (happy ^ ^ during outro & big smiles, open + blinking while explaining!)
        if mood == "outro" or (mood == "wave" and t_local < 1.8):
            blit_rgba(canv, SP_EYES_HAPPY, M_body)
        else:
            blit_rgba(canv, SP_EYES_BLINK if is_blink else SP_EYES_OPEN, M_body)

        # Lip-sync mouth!
        blit_rgba(canv, pick_mouth(lip_val, thirsty=False), M_body)

        # Daisy subtle sway
        d_rot = 6.5 * math.sin(ph - 0.5)
        M_daisy = mat_mul(M_body, affine_matrix_2d(300, 121, 300, 121, d_rot))
        blit_rgba(canv, SP_DAISY, M_daisy)

        # Golden sparkles around daisy during mandacaru origin & outro!
        if mood in ("mandacaru", "outro"):
            s1 = max(0.0, math.sin(t_local * 3.8))
            s2 = max(0.0, math.sin(t_local * 3.8 + 1.8))
            blit_rgba(canv, SP_SPARK_GOLD, affine_matrix_2d(256, 256, 360, 72, t_local * 35, 0.9 * s1, 0.9 * s1))
            blit_rgba(canv, SP_SPARK_GOLD, affine_matrix_2d(256, 256, 152, 86, -t_local * 30, 0.75 * s2, 0.75 * s2))

    elif mood == "thirsty":
        ph = t_local * 2.0 * math.pi / 2.4
        b_rot = -3.8 - 2.0 * math.sin(ph)
        b_sx = 1.02 + 0.025 * math.sin(ph)
        b_sy = 0.975 - 0.025 * math.sin(ph)
        M_body = affine_matrix_2d(254, 396, 254, 396, b_rot, b_sx, b_sy)

        cv2.ellipse(canv, (256, 456), (78, 12), 0, 0, 360, (17, 22, 23, 30), -1, cv2.LINE_AA)
        blit_rgba(canv, SP_LEG_L)
        blit_rgba(canv, SP_LEG_R)

        blit_rgba(canv, SP_ARM_DROOP_L, M_body)
        arm_r = -5.5 * math.sin(ph * 1.5)
        blit_rgba(canv, SP_ARM_PLEAD_R, mat_mul(M_body, affine_matrix_2d(328, 326, 328, 326, arm_r)))
        blit_rgba(canv, SP_CORE, M_body)

        blit_rgba(canv, SP_EYES_BLINK if is_blink else SP_EYES_PLEAD, M_body)
        blit_rgba(canv, pick_mouth(lip_val, thirsty=True), M_body)

        d_rot = -16.0 - 5.0 * math.sin(ph)
        blit_rgba(canv, SP_DAISY, mat_mul(M_body, affine_matrix_2d(300, 121, 300, 121, d_rot)))

        # Sliding sweat drop
        sw_cyc = (t_local % 2.4) / 2.4
        if sw_cyc < 0.8:
            sw_y = -6.0 + 36.0 * (sw_cyc / 0.8)
            sw_a = min(1.0, sw_cyc / 0.12) * min(1.0, (0.8 - sw_cyc) / 0.18)
            blit_rgba(canv, SP_SWEAT, mat_mul(M_body, affine_matrix_2d(198, 304, 198, 304 + sw_y)), alpha_mul=sw_a)

        # Bobbing water bubble
        bub_y = -6.0 * math.sin(ph * 1.5)
        bub_s = 1.0 + 0.045 * math.sin(ph * 1.5)
        blit_rgba(canv, SP_BUBBLE, affine_matrix_2d(406, 224, 406, 224 + bub_y, 0.0, bub_s, bub_s))

    elif mood == "kpop":
        cyc = (t_local % 2.4) / 2.4
        b_rot = -1.5 - 2.5 * math.sin(cyc * 2 * math.pi)
        b_sx = 1.0 + 0.02 * math.sin(cyc * 4 * math.pi)
        b_sy = 1.0 - 0.02 * math.sin(cyc * 4 * math.pi)
        M_body = affine_matrix_2d(254, 396, 254, 396, b_rot, b_sx, b_sy)

        cv2.ellipse(canv, (256, 456), (78, 12), 0, 0, 360, (17, 22, 23, 30), -1, cv2.LINE_AA)
        blit_rgba(canv, SP_LEG_L)
        blit_rgba(canv, SP_LEG_R)
        blit_rgba(canv, SP_ARM_HIP_L, M_body)

        # Crisp K-pop snap up!
        if cyc < 0.16:
            arm_rot = 20.0 - 26.0 * (cyc / 0.16)
        elif cyc < 0.72:
            arm_rot = -4.0 + 4.0 * math.sin((cyc - 0.16) * 18.0)
        else:
            arm_rot = -4.0 + 24.0 * ((cyc - 0.72) / 0.28)
        blit_rgba(canv, SP_ARM_KPOP_R, mat_mul(M_body, affine_matrix_2d(328, 326, 328, 326, arm_rot)))
        blit_rgba(canv, SP_CORE, M_body)
        blit_rgba(canv, SP_EYES_HAPPY, M_body)
        blit_rgba(canv, pick_mouth(lip_val, thirsty=False), M_body)
        blit_rgba(canv, SP_DAISY, mat_mul(M_body, affine_matrix_2d(300, 121, 300, 121, 7.0 * math.sin(cyc * 2 * math.pi))))

        # Floating coral heart!
        if 0.15 <= cyc <= 0.86:
            u = (cyc - 0.15) / 0.71
            hx = 394 + 34 * math.sin(u * 1.7)
            hy = 226 - 92 * u
            hs = min(1.12, u / 0.12) * (1.0 if u < 0.7 else max(0.0, (1.0 - u) / 0.3))
            ha = min(1.0, u / 0.08) * (1.0 if u < 0.65 else max(0.0, (1.0 - u) / 0.35))
            hr = 10.0 * math.sin(u * 6.0)
            blit_rgba(canv, SP_HEART, affine_matrix_2d(388, 206, hx, hy, hr, hs, hs), alpha_mul=ha)
            if 0.10 <= u <= 0.48:
                su = math.sin(((u - 0.10) / 0.38) * math.pi)
                blit_rgba(canv, SP_SPARK_GOLD, affine_matrix_2d(256, 256, 448, 178, u * 60, 0.8 * su, 0.8 * su))
                blit_rgba(canv, SP_SPARK_CORAL, affine_matrix_2d(256, 256, 386, 160, -u * 50, 0.75 * su, 0.75 * su))

    elif mood == "loading":
        cyc = (t_local % 1.4) / 1.4
        # Smooth joyful hop with squash & stretch!
        if cyc < 0.15:  # anticipation
            u = cyc / 0.15
            py, sx, sy = 464 + 4 * u, 0.92 + 0.07 * u, 0.92 - 0.07 * u
            in_air = False
        elif cyc < 0.60:  # hop arc
            u = (cyc - 0.15) / 0.45
            arc = math.sin(u * math.pi)
            py = 468 - 36 * arc
            sx = 0.92 - 0.04 * math.sin(u * 2 * math.pi)
            sy = 0.92 + 0.05 * arc
            in_air = (arc > 0.22)
        elif cyc < 0.76:  # landing squash & settle
            u = (cyc - 0.60) / 0.16
            sq = math.sin(u * math.pi)
            py, sx, sy = 464 + 4 * sq, 0.92 + 0.08 * sq, 0.92 - 0.08 * sq
            in_air = False
        else:  # grounded rest
            py, sx, sy, in_air = 464, 0.92, 0.92, False

        sh_scale = max(0.58, 0.92 - (464 - py) * 0.009)
        sh_a = int(32 * (sh_scale / 0.92))
        cv2.ellipse(canv, (256, 474), (int(78 * sh_scale), int(12 * sh_scale)), 0, 0, 360, (17, 22, 23, sh_a), -1, cv2.LINE_AA)

        j_rot = 2.5 * math.sin(cyc * 2 * math.pi) if in_air else 0.0
        M_root = affine_matrix_2d(254, 446, 254, py, j_rot, sx, sy)

        leg_k = 15.0 * max(0.0, (464 - py) / 36.0)
        blit_rgba(canv, SP_LEG_L, mat_mul(M_root, affine_matrix_2d(233, 396, 233, 396, leg_k)))
        blit_rgba(canv, SP_LEG_R, mat_mul(M_root, affine_matrix_2d(279, 396, 279, 396, -leg_k)))

        arm_lift = -76.0 + 82.0 * max(0.0, (464 - py) / 36.0)
        blit_rgba(canv, SP_ARM_CHEER_L, mat_mul(M_root, affine_matrix_2d(178, 326, 178, 326, arm_lift)))
        blit_rgba(canv, SP_ARM_WAVE_R, mat_mul(M_root, affine_matrix_2d(328, 326, 328, 326, -arm_lift)))
        blit_rgba(canv, SP_CORE, M_root)

        blit_rgba(canv, SP_EYES_HAPPY if in_air else (SP_EYES_BLINK if is_blink else SP_EYES_OPEN), M_root)
        blit_rgba(canv, pick_mouth(lip_val, thirsty=False), M_root)
        blit_rgba(canv, SP_DAISY, mat_mul(M_root, affine_matrix_2d(300, 121, 300, 121, 16.0 * max(0.0, (464 - py) / 36.0))))

    return canv

# ==============================================================================
# 4. STUDIO SCENE BACKGROUNDS & TYPOGRAPHY (1920x1080)
# ==============================================================================
F_BLACK = ImageFont.truetype(r"C:\Windows\Fonts\seguibl.ttf", 74)
F_TITLE_LG = ImageFont.truetype(r"C:\Windows\Fonts\seguibl.ttf", 80)
F_TAG = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 24)
F_CHIP = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 26)
F_SUB = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 34)
F_BRAND = ImageFont.truetype(r"C:\Windows\Fonts\seguibl.ttf", 30)
F_URL = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 26)

SCENE_THEMES = {
    "wave":      {"bg1": (251, 249, 245), "bg2": (237, 247, 245), "accent": (14, 92, 83),   "pill_bg": (226, 244, 241), "pill_fg": (14, 92, 83)},
    "mandacaru": {"bg1": (255, 247, 232), "bg2": (253, 233, 206), "accent": (184, 92, 36),  "pill_bg": (253, 235, 212), "pill_fg": (156, 74, 25)},
    "thirsty":   {"bg1": (244, 250, 252), "bg2": (231, 244, 250), "accent": (14, 92, 83),   "pill_bg": (222, 242, 252), "pill_fg": (16, 98, 138)},
    "kpop":      {"bg1": (255, 247, 245), "bg2": (253, 237, 233), "accent": (196, 65, 50),  "pill_bg": (253, 229, 224), "pill_fg": (176, 52, 38)},
    "loading":   {"bg1": (255, 251, 240), "bg2": (252, 242, 218), "accent": (156, 102, 4),  "pill_bg": (254, 240, 202), "pill_fg": (140, 90, 0)},
    "outro":     {"bg1": (244, 250, 248), "bg2": (253, 241, 228), "accent": (14, 92, 83),   "pill_bg": (226, 244, 241), "pill_fg": (14, 92, 83)},
}

def build_scene_bg(mood):
    th = SCENE_THEMES[mood]
    # Smooth vertical-diagonal gradient
    yy, xx = np.mgrid[0:H, 0:W]
    grad = np.clip((yy / H) * 0.7 + (xx / W) * 0.3, 0, 1)[:, :, None]
    c1 = np.array(th["bg1"], dtype=np.float32)
    c2 = np.array(th["bg2"], dtype=np.float32)
    arr = np.clip(c1 * (1 - grad) + c2 * grad, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr, mode="RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Decorative botanical blobs & Sertão sun/hills for Mandacaru scene!
    if mood == "mandacaru":
        # Warm Sertão sun behind mascot stage!
        d.ellipse([1080, 120, 1680, 720], fill=(247, 172, 22, 42))
        d.ellipse([1155, 195, 1605, 645], fill=(247, 172, 22, 65))
        # Rolling Caatinga hills at bottom
        d.ellipse([-200, 760, 1100, 1320], fill=(237, 150, 93, 45))
        d.ellipse([800, 720, 2200, 1340], fill=(82, 158, 150, 48))
        # Subtle Brazilian palette bar (green, gold, teal) top accent
        d.rounded_rectangle([120, 95, 168, 107], radius=6, fill=(82, 158, 150, 220))
        d.rounded_rectangle([176, 95, 214, 107], radius=6, fill=(247, 172, 22, 230))
        d.rounded_rectangle([222, 95, 250, 107], radius=6, fill=(237, 150, 93, 220))
    else:
        d.ellipse([W - 420, -180, W + 220, 460], fill=(82, 158, 150, 32))
        d.ellipse([-220, H - 360, 420, H + 260], fill=(237, 150, 93, 32))
        if mood != "outro":
            # Clean elevated white circular/rounded stage card behind mascot on the right!
            d.rounded_rectangle([1070, 165, 1785, 865], radius=64, fill=(255, 255, 255, 215), outline=(224, 233, 231, 255), width=4)

    img = Image.alpha_composite(img, ov)
    d2 = ImageDraw.Draw(img)
    # Crisp Kaktu Brand Header (top-left & top-right)
    d2.text((120, 50), "KAKTU", font=F_BRAND, fill=(14, 92, 83, 255))
    d2.text((246, 54), "·  O app de plantas do Brasil", font=F_URL, fill=(86, 107, 104, 255))
    d2.text((W - 310, 54), "kaktu.com.br", font=F_URL, fill=(86, 107, 104, 255))
    return img.convert("RGB")

SCENE_BGS = {m: build_scene_bg(m) for m in SCENE_THEMES}

def ease_out_cubic(x):
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3

def render_scene_frame(sc, t_global, lip_val):
    mood = sc["mood"]
    t_loc = t_global - sc["t_start"]
    th = SCENE_THEMES[mood]

    frame = SCENE_BGS[mood].copy()
    d = ImageDraw.Draw(frame, "RGBA")

    # Entrance animation progress (0..1 over first 0.55s)
    ent = ease_out_cubic(t_loc / 0.55)
    slide_y = int((1.0 - ent) * 34)
    alpha_ent = int(255 * ent)

    # Render animated mascot!
    mascot_rgba = render_mascot_frame(mood, t_loc, lip_val)

    if mood == "outro":
        # Centered celebratory hero layout!
        m_sz = 610
        m_pil = Image.fromarray(mascot_rgba, "RGBA").resize((m_sz, m_sz), Image.Resampling.LANCZOS)
        # Soft glowing aura behind mascot
        d.ellipse([W//2 - 290, 125, W//2 + 290, 705], fill=(255, 255, 255, 200), outline=(224, 235, 232, 255), width=4)
        frame.paste(m_pil, (W // 2 - m_sz // 2, 115 + slide_y // 2), m_pil)

        # Headline cleanly centered below hero? Better: left-right balanced or title at top!
        # Let's place title cleanly at left and mascot at right? Wait — outro centered is awesome if headline is compact at top/left!
        # Let's check vertical space: top bar ends y=92, mascot 115..725, title y=735, subtitle y=915!
        ttl = "Vamos juntos fazer a Kaktu florescer!"
        tw = d.textlength(ttl, font=F_BLACK)
        d.text(((W - tw) / 2, 728 + slide_y // 2), ttl, font=F_BLACK, fill=(17, 22, 23, alpha_ent))
        sub_url = "kaktu.com.br  ·  100% Brasileiro  ·  Leve em Lottie"
        uw = d.textlength(sub_url, font=F_CHIP)
        d.rounded_rectangle([(W - uw)/2 - 28, 822, (W + uw)/2 + 28, 872], radius=25, fill=(*th["pill_bg"], alpha_ent))
        d.text(((W - uw)/2, 830), sub_url, font=F_CHIP, fill=(*th["pill_fg"], alpha_ent))
    else:
        # Clean asymmetric 16:9 studio layout: Kinetic Typography LEFT (x=120..990), Live Mascot RIGHT (x=1070..1785)!
        # 1. Kicker Tag Pill
        tag = sc["tag"]
        tw = d.textlength(tag, font=F_TAG)
        d.rounded_rectangle([120, 210 + slide_y, 120 + tw + 44, 260 + slide_y], radius=25, fill=(*th["pill_bg"], alpha_ent))
        d.text((142, 220 + slide_y), tag, font=F_TAG, fill=(*th["pill_fg"], alpha_ent))

        # 2. Big Bold Headline
        y_line = 290 + slide_y
        for line in sc["title"].split("\n"):
            d.text((120, y_line), line, font=F_TITLE_LG, fill=(17, 22, 23, alpha_ent))
            y_line += 96

        # 3. Staggered Animated Feature Chips
        cx, cy = 120, y_line + 38
        for idx, chip in enumerate(sc["chips"]):
            ce = ease_out_cubic((t_loc - 0.25 - idx * 0.16) / 0.42)
            if ce <= 0.01:
                continue
            cw = d.textlength(chip, font=F_CHIP) + 52
            if cx + cw > 1000:
                cx = 120
                cy += 68
            cy_anim = cy + int((1.0 - ce) * 20)
            ca = int(255 * ce)
            d.rounded_rectangle([cx, cy_anim, cx + cw, cy_anim + 52], radius=16, fill=(255, 255, 255, ca), outline=(*th["accent"], int(110 * ce)), width=2)
            # Small colored dot inside chip
            d.ellipse([cx + 16, cy_anim + 19, cx + 30, cy_anim + 33], fill=(*th["accent"], ca))
            d.text((cx + 38, cy_anim + 9), chip, font=F_CHIP, fill=(27, 40, 38, ca))
            cx += cw + 16

        # 4. Live Talking Mascot on right stage!
        m_sz = 670
        m_pil = Image.fromarray(mascot_rgba, "RGBA").resize((m_sz, m_sz), Image.Resampling.LANCZOS)
        # Subtle pop-in scale on mascot entrance
        m_off = int((1.0 - ent) * 28)
        frame.paste(m_pil, (1092, 180 + m_off), m_pil)

    # 5. Crisp Kinetic Subtitles Pill at bottom center (synced to active speech!)
    if sc["t_sp0"] - 0.08 <= t_global <= sc["t_sp1"] + 0.18:
        sp_u = np.clip((t_global - sc["t_sp0"]) / max(0.1, sc["t_sp1"] - sc["t_sp0"]), 0.0, 0.999)
        sub_txt = ""
        for b0, b1, btxt in sc["beats"]:
            if b0 <= sp_u <= b1:
                sub_txt = btxt
                break
        if sub_txt:
            sw = d.textlength(sub_txt, font=F_SUB)
            bx0 = (W - sw) / 2 - 36
            bx1 = (W + sw) / 2 + 36
            by0, by1 = 955, 1026
            d.rounded_rectangle([bx0, by0, bx1, by1], radius=22, fill=(17, 22, 23, 215))
            d.text(((W - sw) / 2, by0 + 14), sub_txt, font=F_SUB, fill=(255, 255, 255, 255))

    # 6. Sleek bottom progress bar (Kaktu teal!)
    prog = np.clip(t_global / total_dur, 0.0, 1.0)
    d.rectangle([0, H - 8, W, H], fill=(220, 230, 228, 180))
    d.rectangle([0, H - 8, int(W * prog), H], fill=(82, 158, 150, 255))

    return np.array(frame, dtype=np.uint8)  # RGB

# ==============================================================================
# 5. PIPE ALL FRAMES + MASTER AUDIO DIRECTLY INTO FFMPEG (H.264 + AAC!)
# ==============================================================================
cmd = [
    FFMPEG, "-y",
    "-f", "rawvideo",
    "-vcodec", "rawvideo",
    "-s", f"{W}x{H}",
    "-pix_fmt", "rgb24",
    "-r", str(FPS),
    "-i", "-",
    "-i", AUDIO_WAV,
    "-c:v", "libx264",
    "-preset", "medium",
    "-crf", "18",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    "-b:a", "192k",
    "-shortest",
    "-movflags", "+faststart",
    VIDEO_OUT,
]
print(f"Rendering {N_FRAMES} frames ({total_dur:.2f}s) to {VIDEO_OUT}...")
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Pre-pick 1 QA frame from the middle of each scene to verify visually!
qa_frames_target = {int((s["t_sp0"] + s["t_sp1"]) * 0.5 * FPS): s["id"] for s in scenes}

TRANS_DUR = 0.36  # Smooth 0.36s cross-dissolve between scenes!

for fi in range(N_FRAMES):
    t = fi / FPS
    # Find active scene index
    s_idx = 0
    for idx, s in enumerate(scenes):
        if s["t_start"] <= t < s["t_end"]:
            s_idx = idx
            break
    else:
        s_idx = len(scenes) - 1

    sc = scenes[s_idx]
    lip = float(lipsync[fi])
    rgb = render_scene_frame(sc, t, lip)

    # Smooth cross-dissolve at scene start (except Scene 0)
    if s_idx > 0 and (t - sc["t_start"]) < TRANS_DUR:
        u = (t - sc["t_start"]) / TRANS_DUR
        prev_rgb = render_scene_frame(scenes[s_idx - 1], t, 0.0)
        rgb = np.clip(prev_rgb.astype(np.float32) * (1.0 - u) + rgb.astype(np.float32) * u, 0, 255).astype(np.uint8)

    # Gentle fade-in (0.4s) and fade-out (0.6s)
    if t < 0.40:
        u = t / 0.40
        rgb = np.clip(rgb.astype(np.float32) * u + 251.0 * (1.0 - u), 0, 255).astype(np.uint8)
    elif (total_dur - t) < 0.55:
        u = max(0.0, (total_dur - t) / 0.55)
        rgb = np.clip(rgb.astype(np.float32) * u + 251.0 * (1.0 - u), 0, 255).astype(np.uint8)

    if fi in qa_frames_target:
        cv2.imwrite(os.path.join(QA_DIR, f"qa_{qa_frames_target[fi]}.png"), cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))

    proc.stdin.write(rgb.tobytes())
    if fi % 300 == 0:
        print(f"  Progress: {fi}/{N_FRAMES} frames ({100*fi/N_FRAMES:.0f}%)")

proc.stdin.close()
stderr_text = proc.stderr.read().decode("utf-8", errors="replace")
ret = proc.wait()
if ret != 0:
    print("FFMPEG ERROR:\n", stderr_text)
    raise RuntimeError(f"ffmpeg exited with code {ret}")

print(f"DONE! Video written to {VIDEO_OUT} ({os.path.getsize(VIDEO_OUT):,} bytes)")
