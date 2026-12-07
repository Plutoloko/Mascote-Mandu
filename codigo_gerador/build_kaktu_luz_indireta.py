import json
import math
import os
import sys

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig

OUT_PROJECT = rig.OUT_PROJECT
VERIFY_DIR = rig.VERIFY_DIR
LOTTIE_INDIRECT = os.path.join(OUT_PROJECT, "kaktu_luz_indireta.json")

# Cozy indoor / indirect sunlight palette matching Kaktu brand!
C_SKY = "#D8F1FA"
C_SKY_WARM = "#FFF6DC"
C_SUN_FILL = "#F7AC16"
C_SUN_INNER = "#FFD460"
C_WOOD_FRAME = "#D99B66"
C_WOOD_SILL = "#C4814C"
C_CURTAIN = "#FFF6E6"
C_LIGHT_BEAM = "#FFE89E"
C_CHEEK = "#F2846E"

MASCOT_SCALE = 82.0
MASCOT_GROUND_X = 282.0
MASCOT_GROUND_Y = 466.0

def rounded_rect_path(x, y, w, h, r):
    k = 0.5522847498307936
    kr = r * k
    return rig.path_from_cubics((x + r, y), [
        ((x + r, y), (x + w - r, y), (x + w - r, y)),
        ((x + w - r + kr, y), (x + w, y + r - kr), (x + w, y + r)),
        ((x + w, y + r), (x + w, y + h - r), (x + w, y + h - r)),
        ((x + w, y + h - r + kr), (x + w - r + kr, y + h), (x + w - r, y + h)),
        ((x + w - r, y + h), (x + r, y + h), (x + r, y + h)),
        ((x + r - kr, y + h), (x, y + h - r + kr), (x, y + h - r)),
        ((x, y + h - r), (x, y + r), (x, y + r)),
        ((x, y + r - kr), (x + r - kr, y), (x + r, y)),
    ], closed=True)

WX, WY, WW, WH = 58.0, 42.0, 376.0, 276.0
win_outer = rounded_rect_path(WX, WY, WW, WH, 22.0)
win_glass = rounded_rect_path(WX + 16.0, WY + 16.0, WW - 32.0, WH - 32.0, 12.0)
win_sky_warm = rig.poly_path([
    (WX + 16.0, WY + 16.0), (WX + 250.0, WY + 16.0),
    (WX + 16.0, WY + 218.0),
], closed=True)
win_sill = rounded_rect_path(WX - 16.0, WY + WH - 10.0, WW + 32.0, 22.0, 9.0)

mullion_v = rig.poly_path([
    (WX + WW * 0.5 - 5.5, WY + 14.0), (WX + WW * 0.5 + 5.5, WY + 14.0),
    (WX + WW * 0.5 + 5.5, WY + WH - 14.0), (WX + WW * 0.5 - 5.5, WY + WH - 14.0),
], closed=True)
mullion_h = rig.poly_path([
    (WX + 14.0, WY + WH * 0.52 - 5.5), (WX + WW - 14.0, WY + WH * 0.52 - 5.5),
    (WX + WW - 14.0, WY + WH * 0.52 + 5.5), (WX + 14.0, WY + WH * 0.52 + 5.5),
], closed=True)

# Sun positioned cleanly in the CENTER of the upper-left glass pane — 100% clear of the curtain AND mullion!
SUN_CX, SUN_CY = 166.0, 114.0
sun_glow = rig.ellipse_path(SUN_CX, SUN_CY, 37.0, 37.0)
sun_core = rig.ellipse_path(SUN_CX, SUN_CY, 20.0, 20.0)
sun_inner_hi = rig.ellipse_path(SUN_CX - 3.0, SUN_CY - 3.0, 13.5, 13.5)

sun_rays = []
for k in range(8):
    ang = math.radians(k * 45.0)
    ca, sa = math.cos(ang), math.sin(ang)
    r0 = 26.0
    r1 = 35.0 if (k % 2 == 0) else 32.0
    sun_rays.append(rig.poly_path([
        (SUN_CX + ca * r0, SUN_CY + sa * r0),
        (SUN_CX + ca * r1, SUN_CY + sa * r1),
    ], closed=False))

# Soft little cloud visible outside through the upper-right / lower-left pane
cloud_p1 = rig.ellipse_path(344, 124, 24, 10.5)
cloud_p2 = rig.ellipse_path(334, 117, 13, 9.5)
cloud_p3 = rig.ellipse_path(354, 118, 11, 8.5)

# Sleek breezy curtains neatly framing the outer left & right edges (clear of the sun!)
curtain_l = rig.path_from_cubics((WX + 14.0, WY + 14.0), [
    ((WX + 36.0, WY + 14.0), (WX + 50.0, WY + 14.0), (WX + 56.0, WY + 14.0)),
    ((WX + 50.0, WY + 84.0), (WX + 42.0, WY + 140.0), (WX + 22.0, WY + 188.0)),
    ((WX + 38.0, WY + 220.0), (WX + 44.0, WY + 244.0), (WX + 40.0, WY + 260.0)),
    ((WX + 28.0, WY + 262.0), (WX + 20.0, WY + 262.0), (WX + 14.0, WY + 260.0)),
    ((WX + 14.0, WY + 180.0), (WX + 14.0, WY + 90.0), (WX + 14.0, WY + 14.0)),
], closed=True)

curtain_r = rig.path_from_cubics((WX + WW - 14.0, WY + 14.0), [
    ((WX + WW - 36.0, WY + 14.0), (WX + WW - 50.0, WY + 14.0), (WX + WW - 56.0, WY + 14.0)),
    ((WX + WW - 50.0, WY + 84.0), (WX + WW - 42.0, WY + 140.0), (WX + WW - 22.0, WY + 188.0)),
    ((WX + WW - 38.0, WY + 220.0), (WX + WW - 44.0, WY + 244.0), (WX + WW - 40.0, WY + 260.0)),
    ((WX + WW - 28.0, WY + 262.0), (WX + WW - 20.0, WY + 262.0), (WX + WW - 14.0, WY + 260.0)),
    ((WX + WW - 14.0, WY + 180.0), (WX + WW - 14.0, WY + 90.0), (WX + WW - 14.0, WY + 14.0)),
], closed=True)

# Clean diagonal indirect light shafts INSIDE the window glass + softly grazing the room BEHIND Mandu!
# (Originates cleanly from the top glass edge y=58 down to the window sill y=302 -> zero awkward floating edges!)
beam_glass_1 = rig.poly_path([
    (112, 58), (196, 58), (332, 302), (242, 302)
], closed=True)
beam_glass_2 = rig.poly_path([
    (226, 58), (274, 58), (402, 302), (354, 302)
], closed=True)

# Floating soft golden dust motes in the warm indoor air!
mote_1 = rig.ellipse_path(164, 224, 4.2, 4.2)
mote_2 = rig.ellipse_path(216, 178, 3.2, 3.2)
mote_3 = rig.ellipse_path(132, 266, 3.5, 3.5)

# Cozy relaxed arms for Mandu indoors
arm_left_cozy = rig.path_from_cubics((178, 326), [((162, 338), (156, 358), (158, 378))], closed=False)
hand_left_p = rig.ellipse_path(156, 387, 9.8, 13.0, rot_deg=10)
hand_left_t = rig.ellipse_path(165, 386, 4.4, 7.6, rot_deg=-22)

arm_right_cozy = rig.path_from_cubics((328, 326), [((344, 338), (350, 358), (348, 378))], closed=False)
hand_right_p = rig.ellipse_path(350, 387, 9.8, 13.0, rot_deg=-10)
hand_right_t = rig.ellipse_path(341, 386, 4.4, 7.6, rot_deg=22)

cheek_l = rig.ellipse_path(209, 341, 8.2, 4.6)
cheek_r = rig.ellipse_path(299, 341, 8.2, 4.6)

def build_lottie_luz_indireta():
    op = 96  # 3.2s peaceful seamless loop

    sun_rays_rot = rig.kf_1d([(0, 0.0, 0.0, 0.0, 1.0, 1.0), (96, 90.0)])
    sun_pulse = rig.kf_vec([(0,[98,98]),(24,[105,105]),(48,[98,98]),(72,[105,105]),(96,[98,98])])
    sun_glow_op = rig.kf_1d([(0,26),(24,42),(48,26),(72,42),(96,26)])

    cloud_pos = rig.kf_vec([(0,[344,124]),(48,[362,122]),(96,[344,124])], is_pos=True)
    curt_l_rot = rig.kf_1d([(0,-0.8),(24,3.0),(48,-0.5),(72,2.6),(96,-0.8)])
    curt_r_rot = rig.kf_1d([(0, 0.8),(28,-2.6),(52, 0.6),(76,-2.4),(96, 0.8)])

    beam_op = rig.kf_1d([(0,26),(24,44),(48,26),(72,44),(96,26)])

    m1_pos = rig.kf_vec([(0,[164,228]),(48,[174,210]),(96,[164,228])], is_pos=True)
    m1_op  = rig.kf_1d([(0,25),(28,88),(64,40),(96,25)])
    m2_pos = rig.kf_vec([(0,[216,182]),(48,[206,166]),(96,[216,182])], is_pos=True)
    m2_op  = rig.kf_1d([(0,75),(40,25),(76,88),(96,75)])
    m3_pos = rig.kf_vec([(0,[132,270]),(48,[144,252]),(96,[132,270])], is_pos=True)
    m3_op  = rig.kf_1d([(0,35),(48,85),(96,35)])

    body_rot = rig.kf_1d([(0,-1.2),(24,1.8),(48,-1.2),(72,1.8),(96,-1.2)])
    body_scale = rig.kf_vec([(0,[100,100]),(24,[99,101.8]),(48,[100.5,99.6]),(72,[99,101.8]),(96,[100,100])])

    arm_l_rot = rig.kf_1d([(0,0),(24,5),(48,-2),(72,4.5),(96,0)])
    arm_r_rot = rig.kf_1d([(0,0),(24,-5),(48,2),(72,-4.5),(96,0)])

    eyes_scale = rig.kf_vec([
        (0,[100,100]),(30,[100,100]),(33,[104,12]),(36,[100,100]),
        (76,[100,100]),(79,[104,12]),(82,[100,100]),(96,[100,100]),
    ])
    daisy_rot = rig.kf_1d([(0,-2.5),(26,4.5),(52,-2.5),(76,4.0),(96,-2.5)])

    layers = [
        # 1. Floating golden light motes in foreground air
        rig.make_layer(1, "particula_luz_1", op, [rig.shape_fill(mote_1, C_SUN_INNER, 100)], anchor=(164, 224), pos=m1_pos, opacity=m1_op),
        rig.make_layer(2, "particula_luz_2", op, [rig.shape_fill(mote_2, rig.C_WHITE, 100)], anchor=(216, 178), pos=m2_pos, opacity=m2_op),
        rig.make_layer(3, "particula_luz_3", op, [rig.shape_fill(mote_3, C_SUN_INNER, 100)], anchor=(132, 266), pos=m3_pos, opacity=m3_op),

        # 2. MANDU IN FOREGROUND (100% crisp colors, unclouded!)
        rig.make_layer(4, "flor", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, parent=19),
        rig.make_layer(5, "olhos_tranquilos", op, rig.SHAPES_FACE_NEUTRAL_EYES, anchor=(254, 328), scale=eyes_scale, parent=19),
        rig.make_layer(6, "sorriso_e_bochechas", op, [
            rig.shape_fill(cheek_l, C_CHEEK, 50, nm="ch_l"),
            rig.shape_fill(cheek_r, C_CHEEK, 50, nm="ch_r"),
        ] + rig.SHAPES_FACE_NEUTRAL_MOUTH, anchor=(254, 346), parent=19),
        rig.make_layer(7, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=19),
        rig.make_layer(8, "cacto", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=19),
        rig.make_layer(9, "vaso", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=19),
        rig.make_layer(10, "braco_dir", op, [
            rig.shape_stroke(arm_right_cozy, rig.C_INK, 6.0, nm="ar"),
            rig.shape_fill(hand_right_p, rig.C_INK, nm="hrp"),
            rig.shape_fill(hand_right_t, rig.C_INK, nm="hrt"),
        ], anchor=(328, 326), rot=arm_r_rot, parent=19),
        rig.make_layer(11, "braco_esq", op, [
            rig.shape_stroke(arm_left_cozy, rig.C_INK, 6.0, nm="al"),
            rig.shape_fill(hand_left_p, rig.C_INK, nm="hlp"),
            rig.shape_fill(hand_left_t, rig.C_INK, nm="hlt"),
        ], anchor=(178, 326), rot=arm_l_rot, parent=19),
        rig.make_layer(12, "pernas", op, rig.SHAPES_LEGS_STAND, anchor=(256, 446), parent=20),
        rig.make_layer(13, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456), pos=(MASCOT_GROUND_X, 474), scale=(82, 82)),

        # 3. COZY WINDOW BEHIND MANDU (with soft indirect light shafts cleanly inside the window!)
        rig.make_layer(14, "janela_moldura", op, [
            rig.shape_fill(mullion_v, C_WOOD_FRAME, nm="mv_fl"),
            rig.shape_stroke(mullion_v, rig.C_INK, 3.6, nm="mv_st"),
            rig.shape_fill(mullion_h, C_WOOD_FRAME, nm="mh_fl"),
            rig.shape_stroke(mullion_h, rig.C_INK, 3.6, nm="mh_st"),
            rig.shape_stroke(win_glass, rig.C_INK, 4.0, nm="gl_st"),
            rig.shape_stroke(win_outer, rig.C_INK, 5.0, nm="out_st"),
            rig.shape_fill(win_sill, C_WOOD_SILL, nm="sill_fl"),
            rig.shape_stroke(win_sill, rig.C_INK, 4.6, nm="sill_st"),
        ], anchor=(246, 180)),
        rig.make_layer(15, "cortina_esq", op, [
            rig.shape_fill(curtain_l, C_CURTAIN, nm="cl_fl"),
            rig.shape_stroke(curtain_l, rig.C_INK, 3.6, nm="cl_st"),
        ], anchor=(WX + 14.0, WY + 14.0), rot=curt_l_rot),
        rig.make_layer(16, "cortina_dir", op, [
            rig.shape_fill(curtain_r, C_CURTAIN, nm="cr_fl"),
            rig.shape_stroke(curtain_r, rig.C_INK, 3.6, nm="cr_st"),
        ], anchor=(WX + WW - 14.0, WY + 14.0), rot=curt_r_rot),
        # Soft diagonal indirect light beams framed cleanly inside the window glass!
        rig.make_layer(17, "feixes_luz_janela", op, [
            rig.shape_fill(beam_glass_1, C_LIGHT_BEAM, 100, nm="b1"),
            rig.shape_fill(beam_glass_2, rig.C_WHITE, 75, nm="b2"),
        ], anchor=(246, 180), opacity=beam_op),

        # Outside sky + sun + drifting cloud seen cleanly through the glass!
        rig.make_layer(18, "nuvem_fora", op, [
            rig.shape_fill(cloud_p1, rig.C_WHITE, 92, nm="c1"),
            rig.shape_fill(cloud_p2, rig.C_WHITE, 92, nm="c2"),
            rig.shape_fill(cloud_p3, rig.C_WHITE, 92, nm="c3"),
        ], anchor=(344, 124), pos=cloud_pos),
        rig.make_layer(21, "sol_janela_raios", op, [
            rig.shape_stroke(r, rig.C_INK, 6.2, nm=f"rs_{i}") for i, r in enumerate(sun_rays)
        ] + [
            rig.shape_stroke(r, C_SUN_FILL, 3.4, nm=f"rf_{i}") for i, r in enumerate(sun_rays)
        ], anchor=(SUN_CX, SUN_CY), rot=sun_rays_rot, scale=sun_pulse),
        rig.make_layer(22, "sol_janela_disco", op, [
            rig.shape_fill(sun_core, C_SUN_FILL, nm="sd_fl"),
            rig.shape_fill(sun_inner_hi, C_SUN_INNER, 85, nm="sd_hi"),
            rig.shape_stroke(sun_core, rig.C_INK, 3.8, nm="sd_st"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse),
        rig.make_layer(23, "sol_janela_halo", op, [
            rig.shape_fill(sun_glow, C_SUN_FILL, 100, nm="sg"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse, opacity=sun_glow_op),
        rig.make_layer(24, "janela_fundo_ceu", op, [
            rig.shape_fill(win_outer, C_WOOD_FRAME, nm="wf_bg"),
            rig.shape_fill(win_glass, C_SKY, nm="sky"),
            rig.shape_fill(win_sky_warm, C_SKY_WARM, 65, nm="sky_w"),
        ], anchor=(246, 180)),

        # Null hierarchy for Mandu
        rig.make_null(19, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, scale=body_scale, parent=20),
        rig.make_null(20, "mascote_root", op, anchor=(254, 446), pos=(MASCOT_GROUND_X, MASCOT_GROUND_Y), scale=(MASCOT_SCALE, MASCOT_SCALE)),
    ]

    return {
        "v": "5.12.2", "fr": 30, "ip": 0, "op": op, "w": 512, "h": 512,
        "nm": "Kaktu_Mascote_Luz_Indireta", "ddd": 0, "assets": [], "layers": layers,
    }

ind_data = build_lottie_luz_indireta()
with open(LOTTIE_INDIRECT, "w", encoding="utf-8") as f:
    json.dump(ind_data, f, separators=(",", ":"))

inds = {l["ind"] for l in ind_data["layers"]}
for l in ind_data["layers"]:
    if "parent" in l:
        assert l["parent"] in inds
    for k in ["ind", "ty", "nm", "ks", "ip", "op", "st", "sr"]:
        assert k in l
    for k in ["o", "r", "p", "a", "s"]:
        assert k in l["ks"]

print(f"Wrote polished {LOTTIE_INDIRECT} ({os.path.getsize(LOTTIE_INDIRECT):,} bytes) - VALID! layers={len(ind_data['layers'])}, assets=0")
rig.render_lottie_strip(ind_data, [0, 24, 33, 48, 72], os.path.join(VERIFY_DIR, "lottie_luz_indireta_strip.png"))

# Update kaktu_preview.html to include ALL 7 animations!
def load_j(fn):
    with open(os.path.join(OUT_PROJECT, fn), "r", encoding="utf-8") as f:
        return json.load(f)

with open(rig.LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js_code = f.read()

all_anims = [
    ("anim-ind", "1. Luz Indireta (Janela + Sol)", "kaktu_luz_indireta.json · Loop 3,2s", "kaktu_luz_indireta.json"),
    ("anim-half", "2. Meia-Sombra (Guarda-Chuva)", "kaktu_meia_sombra.json · Loop 4,0s", "kaktu_meia_sombra.json"),
    ("anim-sun", "3. Sol Pleno (Óculos Escuros)", "kaktu_sol_pleno.json · Loop 2,4s", "kaktu_sol_pleno.json"),
    ("anim-kpop", "4. Coração Coreano (K-Pop / Like)", "kaktu_coracao_kpop.json · Loop 2,4s", "kaktu_coracao_kpop.json"),
    ("anim-thirsty", "5. Com Sede Pedindo Água (Regar)", "kaktu_sede_agua.json · Loop 2,4s", "kaktu_sede_agua.json"),
    ("anim-wave", "6. Boas-Vindas Acenando", "kaktu_aceno.json · Loop 2,0s", "kaktu_aceno.json"),
    ("anim-load", "7. Pulinho de Loading", "kaktu_loading.json · Loop 1,4s", "kaktu_loading.json"),
]
cards_html = "\n".join([
    f"""    <div class="card">
      <div id="{cid}" class="stage"></div>
      <div class="title">{title}</div>
      <div class="meta">{meta}</div>
      <div class="pill">{os.path.getsize(os.path.join(OUT_PROJECT, fn))/1024:.1f} KB</div>
    </div>""" for cid, title, meta, fn in all_anims
])
js_loads = ",\n".join([
    f"  lottie.loadAnimation({{ container: document.getElementById('{cid}'), renderer: 'svg', loop: true, autoplay: true, animationData: {json.dumps(load_j(fn), separators=(',', ':'))} }})"
    for cid, _, _, fn in all_anims
])

preview_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Mascote Mandu (Kaktu) — 7 Animações Lottie</title>
<style>
  :root {{ --bg: #F6F8F7; --card: #FFFFFF; --text: #142220; --sub: #546966; --border: #DCE5E3; }}
  body.dark {{ --bg: #121A19; --card: #1C2726; --text: #F0F5F4; --sub: #9BB0AD; --border: #2C3B39; }}
  body {{ margin:0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background:var(--bg); color:var(--text); padding:32px 20px; transition: background .25s, color .25s; }}
  .wrap {{ max-width: 1080px; margin: 0 auto; }}
  header {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:16px; margin-bottom:28px; }}
  h1 {{ margin:0; font-size:24px; }}
  p.lead {{ margin:4px 0 0; color:var(--sub); font-size:14px; }}
  .controls {{ display:flex; gap:10px; }}
  button {{ border:1px solid var(--border); background:var(--card); color:var(--text); padding:9px 14px; border-radius:10px; font-weight:600; cursor:pointer; font-size:13px; }}
  button:hover {{ border-color:#529E96; }}
  .grid {{ display:grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap:22px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:20px; padding:20px; display:flex; flex-direction:column; align-items:center; box-shadow: 0 8px 24px rgba(0,0,0,.04); }}
  .stage {{ width:260px; height:260px; display:flex; align-items:center; justify-content:center; }}
  .title {{ font-weight:700; font-size:16px; margin-top:8px; text-align:center; }}
  .meta {{ color:var(--sub); font-size:12.5px; margin-top:4px; text-align:center; }}
  .pill {{ display:inline-block; background:#E6F4F2; color:#0E5C53; padding:3px 10px; border-radius:99px; font-size:12px; font-weight:700; margin-top:8px; }}
  body.dark .pill {{ background:#1F3A37; color:#7DD3C9; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>🌵 Mascote Mandu (Kaktu) — 7 Animações Lottie Prontas</h1>
      <p class="lead">Arquivos 100% vetoriais e fundo transparente, prontos para Android, iOS, Flutter, React Native e Web.</p>
    </div>
    <div class="controls">
      <button onclick="document.body.classList.toggle('dark')">🌓 Modo Claro / Escuro</button>
      <button id="playBtn" onclick="togglePlay()">⏸ Pausar</button>
    </div>
  </header>
  <div class="grid">
{cards_html}
  </div>
</div>
<script>{lottie_js_code}</script>
<script>
const anims = [
{js_loads}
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
print("Updated kaktu_preview.html with all 7 animations!")
