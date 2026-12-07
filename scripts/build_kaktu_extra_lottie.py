import json
import math
import os
import subprocess
import sys

# Reuse exact rig geometry & Lottie helpers from build_kaktu_lottie.py!
sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig

OUT_PROJECT = rig.OUT_PROJECT
VERIFY_DIR = rig.VERIFY_DIR
LOTTIE_KPOP = os.path.join(OUT_PROJECT, "kaktu_coracao_kpop.json")
LOTTIE_THIRSTY = os.path.join(OUT_PROJECT, "kaktu_sede_agua.json")

# Additional brand-consistent accent colors
C_HEART = "#E95744"
C_HEART_HI = "#FF8B7B"
C_WATER = "#5BC0EB"
C_WATER_HI = "#CBEFFF"
C_SWEAT = "#86D5F4"
C_SPARKLE = "#F7AC16"

# ==============================================================================
# NEW VECTOR SHAPES (100% same stroke weight & style as mascot!)
# ==============================================================================

# 1. K-POP FINGER HEART HAND (🫰) anchored cleanly at end of raised right arm (384, 274)
# Look at original video alhpa.mp4: cute rounded black fist/palm with two small crossed tips forming a tiny V/heart at top!
arm_right_kpop = rig.path_from_cubics((328, 326), [
    ((354, 330), (378, 310), (386, 276)),
], closed=False)

# Rounded palm/fist base at (386, 266)
kpop_palm = rig.ellipse_path(386, 267, 13.0, 12.5, rot_deg=8)
# Crossed index finger tip leaning slightly right-up
kpop_finger_r = rig.ellipse_path(392, 250, 5.6, 11.5, rot_deg=26)
# Crossed thumb tip leaning slightly left-up (overlapping index to form crisp K-pop finger heart!)
kpop_finger_l = rig.ellipse_path(381, 251, 5.6, 11.2, rot_deg=-26)
# Tiny crisp white highlight line showing the thumb-over-finger cross (makes K-pop gesture unmistakable!)
kpop_cross_line = rig.path_from_cubics((383, 256), [((386, 253), (389, 251), (391, 249))], closed=False)

# Classic smooth symmetric heart centered at (0, 0) (we'll position/scale it via layer transform!)
def heart_path(cx, cy, s=1.0):
    # Clean symmetric vector heart
    return rig.path_from_cubics((cx, cy + 16 * s), [
        ((cx - 18 * s, cy + 5 * s), (cx - 24 * s, cy - 10 * s), (cx - 14 * s, cy - 18 * s)),
        ((cx - 7 * s, cy - 23 * s), (cx - 1 * s, cy - 18 * s), (cx, cy - 11 * s)),
        ((cx + 1 * s, cy - 18 * s), (cx + 7 * s, cy - 23 * s), (cx + 14 * s, cy - 18 * s)),
        ((cx + 24 * s, cy - 10 * s), (cx + 18 * s, cy + 5 * s), (cx, cy + 16 * s)),
    ], closed=True)

heart_main = heart_path(388, 206, s=1.05)
heart_shine = rig.ellipse_path(378, 196, 3.6, 2.0, rot_deg=-35)

# Cute 4-point sparkle star centered at (cx, cy)
def sparkle_path(cx, cy, r=8.0, inner=2.4):
    pts = [
        (cx, cy - r), (cx + inner, cy - inner),
        (cx + r, cy), (cx + inner, cy + inner),
        (cx, cy + r), (cx - inner, cy + inner),
        (cx - r, cy), (cx - inner, cy - inner),
    ]
    return rig.poly_path(pts, closed=True)

# 2. THIRSTY / WATERING REQUEST SHAPES (kaktu_sede_agua.json)
# Cute pleading puppy eyes (slightly droopy worried eyebrows + glossy big eyes!)
brow_l_sad = rig.path_from_cubics((212, 315), [((218, 314), (225, 311), (232, 307))], closed=False)
brow_r_sad = rig.path_from_cubics((296, 315), [((290, 314), (283, 311), (276, 307))], closed=False)
eye_l_sad = rig.ellipse_path(225, 329, 11.2, 11.2)
eye_l_shine1 = rig.ellipse_path(228.5, 325.0, 3.6, 3.6)
eye_l_shine2 = rig.ellipse_path(221.5, 333.5, 1.8, 1.8)
eye_r_sad = rig.ellipse_path(283, 329, 11.2, 11.2)
eye_r_shine1 = rig.ellipse_path(286.5, 325.0, 3.6, 3.6)
eye_r_shine2 = rig.ellipse_path(279.5, 333.5, 1.8, 1.8)

# Cute thirsty panting mouth with little tongue sticking out!
mouth_pant_bg = rig.path_from_cubics((242, 346), [
    ((248, 342), (260, 342), (266, 346)),
    ((265, 360), (243, 360), (242, 346)),
], closed=True)
mouth_pant_tongue = rig.path_from_cubics((247, 353), [
    ((251, 351), (257, 351), (261, 353)),
    ((261, 367), (247, 367), (247, 353)),
], closed=True)
tongue_crease = rig.path_from_cubics((254, 355), [((254, 358), (254, 361), (254, 363))], closed=False)

# Cute teardrop shape (for floating water drop & tiny sweat drop!)
def drop_path(cx, cy, w=18.0, h=26.0):
    # Tip at top (cx, cy - h*0.6), plump round bottom at (cx, cy + h*0.4)
    return rig.path_from_cubics((cx, cy - h * 0.62), [
        ((cx + w * 0.35, cy - h * 0.15), (cx + w * 0.62, cy + h * 0.08), (cx + w * 0.56, cy + h * 0.28)),
        ((cx + w * 0.48, cy + h * 0.54), (cx - w * 0.48, cy + h * 0.54), (cx - w * 0.56, cy + h * 0.28)),
        ((cx - w * 0.62, cy + h * 0.08), (cx - w * 0.35, cy - h * 0.15), (cx, cy - h * 0.62)),
    ], closed=True)

# Big asking-for-water speech/thought cloud + water drop on upper right!
water_bubble = rig.path_from_cubics((408, 186), [
    ((432, 186), (448, 204), (448, 224)),
    ((448, 246), (430, 262), (406, 262)),
    ((392, 262), (382, 258), (376, 254)),
    ((370, 262), (362, 266), (356, 265)),
    ((360, 257), (364, 249), (366, 243)),
    ((361, 236), (360, 228), (362, 218)),
    ((366, 198), (384, 186), (408, 186)),
], closed=True)

water_drop_main = drop_path(406, 226, w=26.0, h=36.0)
water_drop_shine = rig.ellipse_path(399, 231, 3.0, 6.2, rot_deg=-16)

# Tiny sweat drop sliding gently on left cheek of pot (cleanly inside pot outline!)
sweat_drop = drop_path(198, 304, w=11.0, h=16.5)
sweat_shine = rig.ellipse_path(195.5, 306, 1.5, 2.8, rot_deg=-14)

# Pleading arms for thirsty pose:
# Left arm slightly drooped tiredly down
arm_left_droop = rig.path_from_cubics((178, 326), [((162, 342), (158, 366), (160, 386))], closed=False)
hand_left_droop_p = rig.ellipse_path(158, 394, 9.5, 13.0, rot_deg=6)
hand_left_droop_t = rig.ellipse_path(167, 392, 4.4, 7.5, rot_deg=-20)

# Right arm reaching up gently pleading toward the water drop bubble!
arm_right_plead = rig.path_from_cubics((328, 326), [((352, 328), (368, 314), (376, 294))], closed=False)
hand_right_plead_p = rig.ellipse_path(380, 285, 11.5, 9.0, rot_deg=-24)
hand_right_plead_t = rig.ellipse_path(372, 278, 4.5, 7.2, rot_deg=-45)


# ==============================================================================
# ANIMATION 3: kaktu_coracao_kpop.json (Coração Coreano K-Pop / Like, 2.4s loop)
# ==============================================================================
def build_lottie_kpop_heart():
    op = 72  # 2.4s @ 30fps

    # Cheerful rhythmic body sway leaning gently toward the finger heart
    body_rot = rig.kf_1d([
        (0, -1.5),
        (14, -4.0),    # cute lean as he pops the finger heart!
        (26, 2.5),
        (46, 1.0),
        (60, -2.5),
        (72, -1.5),
    ])
    body_scale = rig.kf_vec([
        (0, [100, 100]),
        (10, [103, 97]),     # little anticipation squish
        (18, [97, 103.5]),   # happy pop when heart appears!
        (30, [100, 100]),
        (52, [99, 101]),
        (72, [100, 100]),
    ])

    # Right arm raises into the crisp K-pop finger heart snap & gently pulses!
    arm_r_rot = rig.kf_1d([
        (0, 22.0),     # relaxed slightly lower
        (12, -8.0),    # crisp snap UP into finger heart!
        (17, 2.0),     # cute settle bounce
        (26, -3.0),
        (42, 3.0),
        (56, 20.0),    # relaxes gently before loop
        (72, 22.0),
    ])

    # Daisy flower joyful follow-through tilt
    daisy_rot = rig.kf_1d([
        (0, -3.0),
        (16, 10.0),
        (32, -5.0),
        (52, 4.0),
        (72, -3.0),
    ])

    # Floating coral-red K-pop heart pops right from fingertips and floats cleanly in open space beside the cactus arm!
    heart_pos = rig.kf_vec([
        (0, [392, 226]),
        (12, [392, 226]),
        (22, [414, 198]),
        (44, [426, 160]),
        (60, [422, 134]),
        (72, [392, 226]),
    ], is_pos=True)
    heart_scale = rig.kf_vec([
        (0, [0, 0]),
        (12, [0, 0]),
        (19, [118, 118]),   # juicy pop overshoot!
        (24, [96, 96]),
        (30, [106, 106]),   # gentle heartbeat pulse
        (42, [100, 100]),
        (58, [72, 72]),
        (62, [0, 0]),
        (72, [0, 0]),
    ])
    heart_rot = rig.kf_1d([
        (0, -12.0),
        (12, -12.0),
        (22, 8.0),
        (38, -6.0),
        (58, 10.0),
        (72, -12.0),
    ])
    heart_op = rig.kf_1d([
        (0, 0),
        (12, 0),
        (15, 100),
        (44, 100),
        (60, 0),
        (72, 0),
    ])

    # Cute mini sparkle popping next to the heart!
    sp1_scale = rig.kf_vec([(0,[0,0]),(14,[0,0]),(22,[115,115]),(32,[0,0]),(72,[0,0])])
    sp2_scale = rig.kf_vec([(0,[0,0]),(20,[0,0]),(28,[105,105]),(38,[0,0]),(72,[0,0])])

    layers = [
        # 1. Sparkle 1 & 2 (front, aligned with polished heart float!)
        rig.make_layer(1, "brilho_1", op, [rig.shape_fill(sparkle_path(450, 178, 9.0, 2.5), C_SPARKLE)], anchor=(450, 178), scale=sp1_scale),
        rig.make_layer(2, "brilho_2", op, [rig.shape_fill(sparkle_path(388, 162, 7.0, 2.0), C_HEART_HI)], anchor=(388, 162), scale=sp2_scale),
        # 3. Floating K-pop coral heart!
        rig.make_layer(3, "coracao_flutuante", op, [
            rig.shape_fill(heart_main, C_HEART, nm="h_fl"),
            rig.shape_fill(heart_shine, C_HEART_HI, 80, nm="h_hi"),
            rig.shape_stroke(heart_main, rig.C_INK, 3.6, nm="h_st"),
        ], anchor=(388, 206), pos=heart_pos, rot=heart_rot, scale=heart_scale, opacity=heart_op),
        # 4. Daisy flower
        rig.make_layer(4, "flor", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, parent=12),
        # 5. Happy laughing face
        rig.make_layer(5, "rosto_feliz", op, rig.SHAPES_FACE_HAPPY, anchor=(254, 336), parent=12),
        # 6. Pot rim
        rig.make_layer(6, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=12),
        # 7. Cactus
        rig.make_layer(7, "cacto", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=12),
        # 8. Pot body + soil
        rig.make_layer(8, "vaso", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=12),
        # 9. Right arm making K-pop finger heart (🫰)
        rig.make_layer(9, "braco_dir_coracao_kpop", op, [
            rig.shape_stroke(arm_right_kpop, rig.C_INK, 6.0, nm="arm_r"),
            rig.shape_fill(kpop_palm, rig.C_INK, nm="palm"),
            rig.shape_fill(kpop_finger_r, rig.C_INK, nm="idx_finger"),
            rig.shape_fill(kpop_finger_l, rig.C_INK, nm="thumb"),
            rig.shape_stroke(kpop_cross_line, rig.C_WHITE, 2.0, 85, nm="finger_cross"),
        ], anchor=(328, 326), rot=arm_r_rot, parent=12),
        # 10. Left arm on hip
        rig.make_layer(10, "braco_esq_cintura", op, [
            rig.shape_stroke(rig.arm_left_hip, rig.C_INK, 6.0, nm="arm_l"),
        ], anchor=(178, 326), parent=12),
        # 11. Grounded legs + soft shadow
        rig.make_layer(11, "pernas", op, rig.SHAPES_LEGS_STAND, anchor=(256, 446)),
        rig.make_layer(13, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456)),
        # 12. Body controller Null
        rig.make_null(12, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, scale=body_scale),
    ]

    return {
        "v": "5.12.2", "fr": 30, "ip": 0, "op": op, "w": 512, "h": 512,
        "nm": "Kaktu_Mascote_Coracao_Kpop", "ddd": 0, "assets": [], "layers": layers,
    }


# ==============================================================================
# ANIMATION 4: kaktu_sede_agua.json (Com Sede Pedindo Água / Regar, 2.4s loop)
# ==============================================================================
def build_lottie_thirsty():
    op = 72  # 2.4s @ 30fps

    # Slow tired breathing / drooping sigh
    body_rot = rig.kf_1d([
        (0, -3.5),
        (20, -6.0),   # droops slightly in tired sigh
        (38, -2.0),   # lifts gently asking for water
        (56, -5.5),
        (72, -3.5),
    ])
    body_scale = rig.kf_vec([
        (0, [102, 97.5]),
        (20, [105, 94.5]),   # heavy thirsty sigh droop!
        (38, [100, 100.5]),  # inhale / pleading lift
        (56, [104.5, 95]),
        (72, [102, 97.5]),
    ])

    # Droopy daisy flower (tilted gently downward showing thirst!)
    daisy_rot = rig.kf_1d([
        (0, -14.0),
        (22, -22.0),
        (40, -12.0),
        (58, -20.0),
        (72, -14.0),
    ])

    # Cute panting tongue pulsing softly!
    tongue_scale = rig.kf_vec([
        (0, [100, 96]),
        (9, [102, 110]),
        (18, [100, 94]),
        (27, [102, 110]),
        (36, [100, 96]),
        (45, [102, 110]),
        (54, [100, 94]),
        (63, [102, 110]),
        (72, [100, 96]),
    ])

    # Subtle cute pleading blink around frames 46-52
    eyes_scale = rig.kf_vec([
        (0, [100, 100]),
        (46, [100, 100]),
        (49, [104, 15]),
        (52, [100, 100]),
        (72, [100, 100]),
    ])

    # Right pleading arm gently gesturing toward the water bubble
    arm_r_rot = rig.kf_1d([
        (0, 4.0),
        (18, -6.0),
        (36, 6.0),
        (54, -5.0),
        (72, 4.0),
    ])

    # Floating water-request speech bubble (bobbing gently + subtle pulse!)
    bubble_pos = rig.kf_vec([
        (0, [406, 224]),
        (18, [406, 214]),
        (36, [406, 224]),
        (54, [406, 214]),
        (72, [406, 224]),
    ], is_pos=True)
    bubble_scale = rig.kf_vec([
        (0, [96, 96]),
        (18, [104, 104]),
        (36, [96, 96]),
        (54, [104, 104]),
        (72, [96, 96]),
    ])

    # Cute sweat drop sliding slowly down pot cheek & fading out cleanly!
    sweat_pos = rig.kf_vec([
        (0, [198, 298]),
        (48, [198, 332]),
        (56, [198, 338]),
        (57, [198, 298]),
        (72, [198, 298]),
    ], is_pos=True)
    sweat_op = rig.kf_1d([
        (0, 0),
        (8, 100),
        (42, 100),
        (54, 0),
        (72, 0),
    ])

    layers = [
        # 1. Floating Water Request Bubble (💧 asking for water!)
        rig.make_layer(1, "balao_agua", op, [
            rig.shape_fill(water_bubble, rig.C_WHITE, nm="bub_fl"),
            rig.shape_stroke(water_bubble, rig.C_INK, 4.2, nm="bub_st"),
            rig.shape_fill(water_drop_main, C_WATER, nm="drop_fl"),
            rig.shape_fill(water_drop_shine, C_WATER_HI, 90, nm="drop_hi"),
            rig.shape_stroke(water_drop_main, rig.C_INK, 3.4, nm="drop_st"),
        ], anchor=(406, 224), pos=bubble_pos, scale=bubble_scale),
        # 2. Cute Sweat Drop sliding down (child of body null ind=14)
        rig.make_layer(2, "gota_suor", op, [
            rig.shape_fill(sweat_drop, C_SWEAT, nm="sw_fl"),
            rig.shape_fill(sweat_shine, rig.C_WHITE, 85, nm="sw_hi"),
            rig.shape_stroke(sweat_drop, rig.C_INK, 2.4, nm="sw_st"),
        ], anchor=(198, 304), pos=sweat_pos, opacity=sweat_op, parent=14),
        # 3. Droopy Daisy flower
        rig.make_layer(3, "flor_murchinha", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, parent=14),
        # 4. Panting tongue (animated softly!)
        rig.make_layer(4, "lingua_ofegante", op, [
            rig.shape_fill(mouth_pant_tongue, rig.C_TONGUE, nm="t_fl"),
            rig.shape_stroke(mouth_pant_tongue, rig.C_INK, 2.8, nm="t_st"),
            rig.shape_stroke(tongue_crease, rig.C_INK, 2.2, nm="t_cr"),
        ], anchor=(254, 353), scale=tongue_scale, parent=14),
        # 5. Mouth opening + worried eyebrows
        rig.make_layer(5, "boca_e_sobrancelhas", op, [
            rig.shape_fill(mouth_pant_bg, rig.C_INK, nm="m_bg"),
            rig.shape_stroke(brow_l_sad, rig.C_INK, 3.8, nm="br_l"),
            rig.shape_stroke(brow_r_sad, rig.C_INK, 3.8, nm="br_r"),
        ], anchor=(254, 336), parent=14),
        # 6. Pleading glossy puppy eyes (with subtle blink!)
        rig.make_layer(6, "olhos_pedindo_agua", op, [
            rig.shape_fill(eye_l_sad, rig.C_INK, nm="el"),
            rig.shape_fill(eye_l_shine1, rig.C_WHITE, nm="el_s1"),
            rig.shape_fill(eye_l_shine2, rig.C_WHITE, nm="el_s2"),
            rig.shape_fill(eye_r_sad, rig.C_INK, nm="er"),
            rig.shape_fill(eye_r_shine1, rig.C_WHITE, nm="er_s1"),
            rig.shape_fill(eye_r_shine2, rig.C_WHITE, nm="er_s2"),
        ], anchor=(254, 329), scale=eyes_scale, parent=14),
        # 7. Pot rim
        rig.make_layer(7, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=14),
        # 8. Cactus
        rig.make_layer(8, "cacto", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=14),
        # 9. Pot body + soil
        rig.make_layer(9, "vaso", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=14),
        # 10. Right arm pleading gently upward
        rig.make_layer(10, "braco_dir_pedindo", op, [
            rig.shape_stroke(arm_right_plead, rig.C_INK, 6.0, nm="arm_r"),
            rig.shape_fill(hand_right_plead_p, rig.C_INK, nm="p_r"),
            rig.shape_fill(hand_right_plead_t, rig.C_INK, nm="t_r"),
        ], anchor=(328, 326), rot=arm_r_rot, parent=14),
        # 11. Left arm drooped tiredly
        rig.make_layer(11, "braco_esq_cansado", op, [
            rig.shape_stroke(arm_left_droop, rig.C_INK, 6.0, nm="arm_l"),
            rig.shape_fill(hand_left_droop_p, rig.C_INK, nm="p_l"),
            rig.shape_fill(hand_left_droop_t, rig.C_INK, nm="t_l"),
        ], anchor=(178, 326), parent=14),
        # 12. Standing legs + shadow
        rig.make_layer(12, "pernas", op, rig.SHAPES_LEGS_STAND, anchor=(256, 446)),
        rig.make_layer(13, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456)),
        # 14. Droopy body controller Null
        rig.make_null(14, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, scale=body_scale),
    ]

    return {
        "v": "5.12.2", "fr": 30, "ip": 0, "op": op, "w": 512, "h": 512,
        "nm": "Kaktu_Mascote_Sede_Agua", "ddd": 0, "assets": [], "layers": layers,
    }

kpop_data = build_lottie_kpop_heart()
thirsty_data = build_lottie_thirsty()

with open(LOTTIE_KPOP, "w", encoding="utf-8") as f:
    json.dump(kpop_data, f, separators=(",", ":"))
with open(LOTTIE_THIRSTY, "w", encoding="utf-8") as f:
    json.dump(thirsty_data, f, separators=(",", ":"))

print(f"Wrote {LOTTIE_KPOP} ({os.path.getsize(LOTTIE_KPOP):,} bytes)")
print(f"Wrote {LOTTIE_THIRSTY} ({os.path.getsize(LOTTIE_THIRSTY):,} bytes)")

# Validate both JSON schemas strictly!
for name, d in [("kaktu_coracao_kpop.json", kpop_data), ("kaktu_sede_agua.json", thirsty_data)]:
    inds = {l["ind"] for l in d["layers"]}
    for l in d["layers"]:
        if "parent" in l:
            assert l["parent"] in inds, f"Missing parent in {name}"
        for k in ["ind", "ty", "nm", "ks", "ip", "op", "st", "sr"]:
            assert k in l
        for k in ["o", "r", "p", "a", "s"]:
            assert k in l["ks"]
    print(f"{name}: VALID! layers={len(d['layers'])}, op={d['op']}, assets={len(d['assets'])}")

# Render real lottie-web keyframe strips via headless Edge for visual inspection!
rig.render_lottie_strip(kpop_data, [0, 14, 22, 36, 52], os.path.join(VERIFY_DIR, "lottie_kpop_strip.png"))
rig.render_lottie_strip(thirsty_data, [0, 14, 26, 40, 49], os.path.join(VERIFY_DIR, "lottie_thirsty_strip.png"))
print("Rendered real lottie-web verification strips for both new animations!")

# Also update kaktu_preview.html in the project folder so it now shows ALL 4 animations!
with open(rig.LOTTIE_WAVE, "r", encoding="utf-8") as f:
    wave_data = json.load(f)
with open(rig.LOTTIE_LOAD, "r", encoding="utf-8") as f:
    load_data = json.load(f)
with open(rig.LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js_code = f.read()

preview_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Mascote Kaktu — Galeria de Animações Lottie</title>
<style>
  :root {{ --bg: #F6F8F7; --card: #FFFFFF; --text: #142220; --sub: #546966; --border: #DCE5E3; }}
  body.dark {{ --bg: #121A19; --card: #1C2726; --text: #F0F5F4; --sub: #9BB0AD; --border: #2C3B39; }}
  body {{ margin:0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background:var(--bg); color:var(--text); padding:32px 20px; transition: background .25s, color .25s; }}
  .wrap {{ max-width: 960px; margin: 0 auto; }}
  header {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:16px; margin-bottom:28px; }}
  h1 {{ margin:0; font-size:24px; }}
  p.lead {{ margin:4px 0 0; color:var(--sub); font-size:14px; }}
  .controls {{ display:flex; gap:10px; }}
  button {{ border:1px solid var(--border); background:var(--card); color:var(--text); padding:9px 14px; border-radius:10px; font-weight:600; cursor:pointer; font-size:13px; }}
  button:hover {{ border-color:#529E96; }}
  .grid {{ display:grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr)); gap:22px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:20px; padding:22px; display:flex; flex-direction:column; align-items:center; box-shadow: 0 8px 24px rgba(0,0,0,.04); }}
  .stage {{ width:280px; height:280px; display:flex; align-items:center; justify-content:center; }}
  .title {{ font-weight:700; font-size:17px; margin-top:8px; }}
  .meta {{ color:var(--sub); font-size:13px; margin-top:4px; text-align:center; }}
  .pill {{ display:inline-block; background:#E6F4F2; color:#0E5C53; padding:3px 10px; border-radius:99px; font-size:12px; font-weight:700; margin-top:8px; }}
  body.dark .pill {{ background:#1F3A37; color:#7DD3C9; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>🌵 Mascote Kaktu — 4 Animações Lottie Prontas</h1>
      <p class="lead">Arquivos 100% vetoriais (sem imagens embutidas), prontos para Android, iOS, Flutter, React Native e Web.</p>
    </div>
    <div class="controls">
      <button onclick="document.body.classList.toggle('dark')">🌓 Modo Claro / Escuro</button>
      <button id="playBtn" onclick="togglePlay()">⏸ Pausar</button>
    </div>
  </header>
  <div class="grid">
    <div class="card">
      <div id="anim-kpop" class="stage"></div>
      <div class="title">1. Coração Coreano (K-Pop / Like)</div>
      <div class="meta">kaktu_coracao_kpop.json · 512×512 · 30 fps · Loop 2,4s</div>
      <div class="pill">{os.path.getsize(LOTTIE_KPOP)/1024:.1f} KB</div>
    </div>
    <div class="card">
      <div id="anim-thirsty" class="stage"></div>
      <div class="title">2. Com Sede Pedindo Água (Regar)</div>
      <div class="meta">kaktu_sede_agua.json · 512×512 · 30 fps · Loop 2,4s</div>
      <div class="pill">{os.path.getsize(LOTTIE_THIRSTY)/1024:.1f} KB</div>
    </div>
    <div class="card">
      <div id="anim-wave" class="stage"></div>
      <div class="title">3. Boas-Vindas Acenando</div>
      <div class="meta">kaktu_aceno.json · 512×512 · 30 fps · Loop 2,0s</div>
      <div class="pill">{os.path.getsize(rig.LOTTIE_WAVE)/1024:.1f} KB</div>
    </div>
    <div class="card">
      <div id="anim-load" class="stage"></div>
      <div class="title">4. Pulinho de Loading</div>
      <div class="meta">kaktu_loading.json · 512×512 · 30 fps · Loop 1,4s</div>
      <div class="pill">{os.path.getsize(rig.LOTTIE_LOAD)/1024:.1f} KB</div>
    </div>
  </div>
</div>
<script>{lottie_js_code}</script>
<script>
const anims = [
  lottie.loadAnimation({{ container: document.getElementById('anim-kpop'), renderer: 'svg', loop: true, autoplay: true, animationData: {json.dumps(kpop_data, separators=(",", ":"))} }}),
  lottie.loadAnimation({{ container: document.getElementById('anim-thirsty'), renderer: 'svg', loop: true, autoplay: true, animationData: {json.dumps(thirsty_data, separators=(",", ":"))} }}),
  lottie.loadAnimation({{ container: document.getElementById('anim-wave'), renderer: 'svg', loop: true, autoplay: true, animationData: {json.dumps(wave_data, separators=(",", ":"))} }}),
  lottie.loadAnimation({{ container: document.getElementById('anim-load'), renderer: 'svg', loop: true, autoplay: true, animationData: {json.dumps(load_data, separators=(",", ":"))} }})
];
let playing = true;
function togglePlay() {{
  playing = !playing;
  anims.forEach(a => playing ? a.play() : a.pause());
  document.getElementById('playBtn').textContent = playing ? '⏸ Pausar' : '▶ Reproduzir';
}}
</script>
</body>
</html>"""
with open(rig.PREVIEW_HTML, "w", encoding="utf-8") as f:
    f.write(preview_html)
print("Updated kaktu_preview.html with all 4 animations!")
