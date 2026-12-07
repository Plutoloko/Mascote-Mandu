import json
import math
import os
import sys

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig

OUT_PROJECT = rig.OUT_PROJECT
VERIFY_DIR = rig.VERIFY_DIR
LOTTIE_INDIRECT = os.path.join(OUT_PROJECT, "kaktu_luz_indireta.json")

# Minimalist cozy zen palette matching Kaktu brand!
C_SKY = "#DDF3FB"
C_SKY_WARM = "#FFF7DF"
C_SUN_FILL = "#F7AC16"
C_SUN_INNER = "#FFD460"
C_WOOD_FRAME = "#E4B282"
C_WOOD_SILL = "#CE915C"
C_LIGHT_BEAM = "#FFE89E"
C_CHEEK = "#F2846E"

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

# ==============================================================================
# 1. SMALL MINIMALIST WINDOW IN UPPER-LEFT (clean, compact, airy: 118x126px!)
# ==============================================================================
WX, WY, WW, WH = 46.0, 44.0, 118.0, 122.0
win_outer = rounded_rect_path(WX, WY, WW, WH, 14.0)
win_glass = rounded_rect_path(WX + 9.0, WY + 9.0, WW - 18.0, WH - 18.0, 8.0)
win_sill = rounded_rect_path(WX - 8.0, WY + WH - 4.0, WW + 16.0, 13.0, 6.0)

# Thin minimalist crossbars (mullions)
mullion_v = rig.poly_path([(WX + WW * 0.5, WY + 8.0), (WX + WW * 0.5, WY + WH - 8.0)], closed=False)
mullion_h = rig.poly_path([(WX + 8.0, WY + WH * 0.52), (WX + WW - 8.0, WY + WH * 0.52)], closed=False)

# Small sun peeking warmly inside the top-left pane of the minimalist window!
SUN_CX, SUN_CY = WX + 36.0, WY + 36.0
sun_glow = rig.ellipse_path(SUN_CX, SUN_CY, 22.0, 22.0)
sun_core = rig.ellipse_path(SUN_CX, SUN_CY, 12.5, 12.5)
sun_hi = rig.ellipse_path(SUN_CX - 2.0, SUN_CY - 2.0, 8.2, 8.2)

sun_rays = []
for k in range(8):
    ang = math.radians(k * 45.0)
    ca, sa = math.cos(ang), math.sin(ang)
    sun_rays.append(rig.poly_path([
        (SUN_CX + ca * 16.5, SUN_CY + sa * 16.5),
        (SUN_CX + ca * 21.5, SUN_CY + sa * 21.5),
    ], closed=False))

# Soft, super delicate diagonal indirect sunbeam emanating from the minimalist window toward Mandu (behind Mandu!)
beam_soft_1 = rig.poly_path([
    (WX + 24.0, WY + 18.0), (WX + 106.0, WY + 18.0),
    (258.0, 260.0), (146.0, 260.0),
], closed=True)
beam_soft_2 = rig.poly_path([
    (WX + 14.0, WY + 74.0), (WX + 80.0, WY + 74.0),
    (216.0, 310.0), (132.0, 310.0),
], closed=True)

# Tiny peaceful floating light motes
mote_1 = rig.ellipse_path(168, 168, 3.8, 3.8)
mote_2 = rig.ellipse_path(132, 220, 2.8, 2.8)
mote_3 = rig.ellipse_path(418, 210, 3.2, 3.2)

# ==============================================================================
# 2. MEDITATING MANDU (Lotus crossed legs + Zen mudra arms + Peaceful closed eyes!)
# ==============================================================================
# Lotus crossed legs right beneath the pot base (y ≈ 396..430):
# Left leg curves out-left to knee (206, 416) and tucks cleanly across to center-right (264, 424)!
lotus_leg_l = rig.path_from_cubics((226, 396), [
    ((202, 404), (196, 420), (218, 426)),
    ((236, 430), (254, 426), (266, 422)),
], closed=False)
lotus_foot_l = rig.ellipse_path(272, 422, 13.5, 7.2, rot_deg=-8)

# Right leg mirrors symmetrically: curves out-right to knee (302, 416) and tucks cleanly across to center-left (244, 424)!
lotus_leg_r = rig.path_from_cubics((282, 396), [
    ((306, 404), (312, 420), (290, 426)),
    ((272, 430), (254, 426), (242, 422)),
], closed=False)
lotus_foot_r = rig.ellipse_path(236, 422, 13.5, 7.2, rot_deg=8)

# Meditating zen arms (mudra pose: elbows out gently, palms resting upward calmly with thumb & index touching!)
arm_left_zen = rig.path_from_cubics((178, 326), [
    ((150, 344), (144, 372), (162, 386)),
    ((172, 394), (186, 394), (196, 388)),
], closed=False)
hand_left_zen_palm = rig.ellipse_path(198, 386, 9.5, 7.2, rot_deg=-15)
hand_left_zen_ring = rig.ellipse_path(203, 380, 4.5, 4.5)  # cute little zen mudra circle!

arm_right_zen = rig.path_from_cubics((328, 326), [
    ((356, 344), (362, 372), (344, 386)),
    ((334, 394), (320, 394), (310, 388)),
], closed=False)
hand_right_zen_palm = rig.ellipse_path(308, 386, 9.5, 7.2, rot_deg=15)
hand_right_zen_ring = rig.ellipse_path(303, 380, 4.5, 4.5)

# Serene meditating face: peaceful downward-curved closed eyes (◡ ◡) + soft gentle smile + warm rosy cheeks!
eye_l_zen = rig.path_from_cubics((213, 325), [((218, 336), (234, 336), (239, 325))], closed=False)
eye_r_zen = rig.path_from_cubics((269, 325), [((274, 336), (290, 336), (295, 325))], closed=False)
mouth_zen = rig.path_from_cubics((245, 346), [((249, 353), (259, 353), (263, 346))], closed=False)
cheek_l = rig.ellipse_path(209, 341, 8.4, 4.6)
cheek_r = rig.ellipse_path(299, 341, 8.4, 4.6)

# ==============================================================================
# BUILD LOTTIE ANIMATION: kaktu_luz_indireta.json (3.6s @ 30fps, 108 frames!)
# ==============================================================================
def build_lottie_luz_indireta():
    op = 108  # 3.6s slow, calming zen seamless loop

    # Gentle meditating levitation / breathing float!
    # Anchored at center-bottom of lotus pose (254, 424), placed cleanly at (270, 444) at 90% scale!
    float_pos = rig.kf_vec([
        (0,   [270, 446]),
        (54,  [270, 426]),   # floats serenely 20px upward while inhaling deeply!
        (108, [270, 446]),   # settles gently downward while exhaling!
    ], is_pos=True)

    # Slow zen breathing (chest expands gently at peak of inhale!)
    zen_scale = rig.kf_vec([
        (0,   [90.0, 90.0]),
        (54,  [89.0, 92.2]),
        (108, [90.0, 90.0]),
    ])

    zen_rot = rig.kf_1d([
        (0,   -0.8),
        (27,   1.0),
        (54,   0.8),
        (81,  -1.0),
        (108, -0.8),
    ])

    # Arms breathe outward super gently in meditation rhythm
    arm_l_rot = rig.kf_1d([(0, 0.0), (54, 4.5), (108, 0.0)])
    arm_r_rot = rig.kf_1d([(0, 0.0), (54, -4.5), (108, 0.0)])

    # Daisy flower gently sways in total peace
    daisy_rot = rig.kf_1d([(0, -2.0), (54, 4.5), (108, -2.0)])

    # Ground shadow softens & shrinks as Mandu floats peacefully upward!
    shadow_scale = rig.kf_vec([
        (0,   [94, 94]),
        (54,  [72, 74]),
        (108, [94, 94]),
    ])
    shadow_op = rig.kf_1d([
        (0,   100),
        (54,   55),
        (108, 100),
    ])

    # Minimalist window sun: calm slow rotation & soft warm glow
    sun_rays_rot = rig.kf_1d([(0, 0.0, 0.0, 0.0, 1.0, 1.0), (108, 90.0)])
    sun_pulse = rig.kf_vec([(0,[98,98]),(54,[106,106]),(108,[98,98])])
    sun_glow_op = rig.kf_1d([(0,24),(54,42),(108,24)])

    # Soft indirect light beam breathing gently from the window
    beam_op = rig.kf_1d([(0, 16), (54, 30), (108, 16)])

    # Peaceful floating golden motes
    m1_pos = rig.kf_vec([(0,[168,176]),(54,[178,156]),(108,[168,176])], is_pos=True)
    m1_op  = rig.kf_1d([(0,20),(40,85),(80,35),(108,20)])
    m2_pos = rig.kf_vec([(0,[132,226]),(54,[144,206]),(108,[132,226])], is_pos=True)
    m2_op  = rig.kf_1d([(0,70),(54,25),(108,70)])
    m3_pos = rig.kf_vec([(0,[418,218]),(54,[410,198]),(108,[418,218])], is_pos=True)
    m3_op  = rig.kf_1d([(0,30),(54,82),(108,30)])

    layers = [
        # 1. Floating peaceful golden motes
        rig.make_layer(1, "particula_1", op, [rig.shape_fill(mote_1, C_SUN_INNER, 100)], anchor=(168, 168), pos=m1_pos, opacity=m1_op),
        rig.make_layer(2, "particula_2", op, [rig.shape_fill(mote_2, C_SUN_INNER, 100)], anchor=(132, 220), pos=m2_pos, opacity=m2_op),
        rig.make_layer(3, "particula_3", op, [rig.shape_fill(mote_3, C_SUN_INNER, 100)], anchor=(418, 210), pos=m3_pos, opacity=m3_op),

        # 2. MEDITATING MANDU (Foreground Protagonist, parented to zen_ctrl ind=20!)
        rig.make_layer(4, "flor", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, parent=20),
        rig.make_layer(5, "rosto_meditando", op, [
            rig.shape_fill(cheek_l, C_CHEEK, 52, nm="ch_l"),
            rig.shape_fill(cheek_r, C_CHEEK, 52, nm="ch_r"),
            rig.shape_stroke(eye_l_zen, rig.C_INK, 4.4, nm="ez_l"),
            rig.shape_stroke(eye_r_zen, rig.C_INK, 4.4, nm="ez_r"),
            rig.shape_stroke(mouth_zen, rig.C_INK, 4.2, nm="mz"),
        ], anchor=(254, 338), parent=20),
        rig.make_layer(6, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=20),
        rig.make_layer(7, "cacto", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=20),

        # Zen hands & arms resting gently in front/beside the lower pot edge!
        rig.make_layer(8, "braco_esq_zen", op, [
            rig.shape_stroke(arm_left_zen, rig.C_INK, 6.0, nm="al"),
            rig.shape_fill(hand_left_zen_palm, rig.C_INK, nm="hlp"),
            rig.shape_fill(hand_left_zen_ring, rig.C_INK, nm="hlr"),
        ], anchor=(178, 326), rot=arm_l_rot, parent=20),
        rig.make_layer(9, "braco_dir_zen", op, [
            rig.shape_stroke(arm_right_zen, rig.C_INK, 6.0, nm="ar"),
            rig.shape_fill(hand_right_zen_palm, rig.C_INK, nm="hrp"),
            rig.shape_fill(hand_right_zen_ring, rig.C_INK, nm="hrr"),
        ], anchor=(328, 326), rot=arm_r_rot, parent=20),

        rig.make_layer(10, "vaso", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=20),

        # Crossed Lotus Legs (meditation pose right beneath pot!)
        rig.make_layer(11, "pernas_lotus", op, [
            rig.shape_stroke(lotus_leg_l, rig.C_INK, 6.4, nm="ll"),
            rig.shape_fill(lotus_foot_l, rig.C_INK, nm="fl"),
            rig.shape_stroke(lotus_leg_r, rig.C_INK, 6.4, nm="lr"),
            rig.shape_fill(lotus_foot_r, rig.C_INK, nm="fr"),
        ], anchor=(254, 412), parent=20),

        # Dynamic floating ground shadow (transparent dark alpha 12%!)
        rig.make_layer(12, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456), pos=(270, 476), scale=shadow_scale, opacity=shadow_op),

        # 3. SOFT INDIRECT LIGHT BEAM (cleanly behind Mandu, streaming from the minimalist window!)
        rig.make_layer(13, "feixe_luz_suave", op, [
            rig.shape_fill(beam_soft_1, C_LIGHT_BEAM, 100, nm="b1"),
            rig.shape_fill(beam_soft_2, C_LIGHT_BEAM, 75, nm="b2"),
        ], anchor=(150, 180), opacity=beam_op),

        # 4. SMALL MINIMALIST WINDOW IN UPPER-LEFT (crisp frame + crossbars + peeking sun!)
        rig.make_layer(14, "janela_moldura", op, [
            rig.shape_stroke(mullion_v, rig.C_INK, 3.6, nm="mv"),
            rig.shape_stroke(mullion_h, rig.C_INK, 3.6, nm="mh"),
            rig.shape_stroke(win_glass, rig.C_INK, 3.2, nm="gl_st"),
            rig.shape_stroke(win_outer, rig.C_INK, 4.4, nm="out_st"),
            rig.shape_fill(win_sill, C_WOOD_SILL, nm="sill_fl"),
            rig.shape_stroke(win_sill, rig.C_INK, 4.0, nm="sill_st"),
        ], anchor=(WX + WW/2, WY + WH/2)),
        rig.make_layer(15, "sol_janela_raios", op, [
            rig.shape_stroke(r, rig.C_INK, 4.8, nm=f"rs_{i}") for i, r in enumerate(sun_rays)
        ] + [
            rig.shape_stroke(r, C_SUN_FILL, 2.4, nm=f"rf_{i}") for i, r in enumerate(sun_rays)
        ], anchor=(SUN_CX, SUN_CY), rot=sun_rays_rot, scale=sun_pulse),
        rig.make_layer(16, "sol_janela_disco", op, [
            rig.shape_fill(sun_core, C_SUN_FILL, nm="sd_fl"),
            rig.shape_fill(sun_hi, C_SUN_INNER, 85, nm="sd_hi"),
            rig.shape_stroke(sun_core, rig.C_INK, 3.2, nm="sd_st"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse),
        rig.make_layer(17, "sol_janela_halo", op, [
            rig.shape_fill(sun_glow, C_SUN_FILL, 100, nm="sg"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse, opacity=sun_glow_op),
        rig.make_layer(18, "janela_fundo_ceu", op, [
            rig.shape_fill(win_outer, C_WOOD_FRAME, nm="wf_bg"),
            rig.shape_fill(win_glass, C_SKY, nm="sky"),
        ], anchor=(WX + WW/2, WY + WH/2)),

        # Zen floating controller Null
        rig.make_null(20, "zen_ctrl", op, anchor=(254, 424), pos=float_pos, rot=zen_rot, scale=zen_scale),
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

print(f"Wrote zen {LOTTIE_INDIRECT} ({os.path.getsize(LOTTIE_INDIRECT):,} bytes) - VALID! layers={len(ind_data['layers'])}, assets=0")
rig.render_lottie_strip(ind_data, [0, 27, 54, 81, 100], os.path.join(VERIFY_DIR, "lottie_luz_indireta_zen_strip.png"))

# Update kaktu_preview.html with the redesigned Luz Indireta!
def load_j(fn):
    with open(os.path.join(OUT_PROJECT, fn), "r", encoding="utf-8") as f:
        return json.load(f)

with open(rig.LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js_code = f.read()

all_anims = [
    ("anim-ind", "1. Luz Indireta (Meditando + Janela)", "kaktu_luz_indireta.json · Loop 3,6s", "kaktu_luz_indireta.json"),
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
print("Updated kaktu_preview.html!")
