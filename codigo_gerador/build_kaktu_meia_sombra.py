import json
import math
import os
import sys

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig

OUT_PROJECT = rig.OUT_PROJECT
VERIFY_DIR = rig.VERIFY_DIR
LOTTIE_HALF_SHADE = os.path.join(OUT_PROJECT, "kaktu_meia_sombra.json")

# Brand-matched colors
C_SUN_FILL = "#F7AC16"
C_SUN_INNER = "#FFD25A"
C_UMB_1 = "#ED965D"      # Terracotta stripe
C_UMB_2 = "#FFF5E4"      # Warm cream stripe
C_UMB_3 = "#529E96"      # Kaktu teal stripe
C_WOOD = "#8C583A"       # Umbrella handle wood
C_SWEAT = "#86D5F4"
C_CHEEK = "#F2846E"

MASCOT_SCALE = 80.0
MASCOT_GROUND_X = 274.0
MASCOT_GROUND_Y = 468.0

# Strong Radiant Sun in upper-left corner (always visible!)
SUN_CX, SUN_CY = 76.0, 72.0
sun_glow = rig.ellipse_path(SUN_CX, SUN_CY, 48.0, 48.0)
sun_core = rig.ellipse_path(SUN_CX, SUN_CY, 25.0, 25.0)
sun_inner_hi = rig.ellipse_path(SUN_CX - 4.0, SUN_CY - 4.0, 17.5, 17.5)

sun_rays = []
for k in range(8):
    ang = math.radians(k * 45.0)
    ca, sa = math.cos(ang), math.sin(ang)
    r0 = 33.5
    r1 = 46.0 if (k % 2 == 0) else 41.5
    sun_rays.append(rig.poly_path([
        (SUN_CX + ca * r0, SUN_CY + sa * r0),
        (SUN_CX + ca * r1, SUN_CY + sa * r1),
    ], closed=False))

# Arms: right arm holds the umbrella grip cleanly at (367, 292) — locked 100% to umbrella pivot!
arm_right_hold = rig.path_from_cubics((328, 326), [
    ((350, 326), (362, 314), (366, 294)),
], closed=False)
hand_right_hold = rig.ellipse_path(367, 292, 10.5, 11.0, rot_deg=-15)

arm_left_hip = rig.path_from_cubics((178, 326), [
    ((154, 338), (148, 356), (158, 369)),
    ((166, 378), (180, 378), (190, 375)),
], closed=False)

# Umbrella geometry raised +28px higher so canopy hovers cleanly ABOVE the cactus dome & spines!
UX = 367.0
APEX_Y = -84.0
RIM_Y = -4.0

umb_pole = rig.path_from_cubics((UX, APEX_Y - 12.0), [((UX, 80.0), (UX, 210.0), (UX, 326.0))], closed=False)
umb_hook = rig.path_from_cubics((UX, 324.0), [((UX, 344.0), (UX + 22.0, 344.0), (UX + 22.0, 326.0))], closed=False)

umb_canopy_full = rig.path_from_cubics((UX - 134.0, RIM_Y), [
    ((UX - 122.0, RIM_Y - 60.0), (UX - 56.0, APEX_Y), (UX, APEX_Y)),
    ((UX + 56.0, APEX_Y), (UX + 122.0, RIM_Y - 60.0), (UX + 134.0, RIM_Y)),
    ((UX + 104.0, RIM_Y - 12.0), (UX + 72.0, RIM_Y - 12.0), (UX + 46.0, RIM_Y)),
    ((UX + 18.0, RIM_Y - 12.0), (UX - 18.0, RIM_Y - 12.0), (UX - 46.0, RIM_Y)),
    ((UX - 72.0, RIM_Y - 12.0), (UX - 104.0, RIM_Y - 12.0), (UX - 134.0, RIM_Y)),
], closed=True)

umb_center_panel = rig.path_from_cubics((UX - 46.0, RIM_Y), [
    ((UX - 42.0, RIM_Y - 50.0), (UX - 20.0, APEX_Y + 2.0), (UX, APEX_Y)),
    ((UX + 20.0, APEX_Y + 2.0), (UX + 42.0, RIM_Y - 50.0), (UX + 46.0, RIM_Y)),
    ((UX + 18.0, RIM_Y - 12.0), (UX - 18.0, RIM_Y - 12.0), (UX - 46.0, RIM_Y)),
], closed=True)

umb_right_panel = rig.path_from_cubics((UX + 46.0, RIM_Y), [
    ((UX + 42.0, RIM_Y - 50.0), (UX + 20.0, APEX_Y + 2.0), (UX, APEX_Y)),
    ((UX + 56.0, APEX_Y), (UX + 122.0, RIM_Y - 60.0), (UX + 134.0, RIM_Y)),
    ((UX + 104.0, RIM_Y - 12.0), (UX + 72.0, RIM_Y - 12.0), (UX + 46.0, RIM_Y)),
], closed=True)

# Subtle partial shade beneath the canopy (soft cone shielding upper-left half!)
shade_cast = rig.path_from_cubics((UX - 118.0, RIM_Y), [
    ((UX - 40.0, RIM_Y - 8.0), (UX + 40.0, RIM_Y - 8.0), (UX + 118.0, RIM_Y)),
    ((UX + 96.0, RIM_Y + 72.0), (UX - 96.0, RIM_Y + 72.0), (UX - 118.0, RIM_Y)),
], closed=True)

# Expressions
eye_l_squint = rig.path_from_cubics((215, 323), [
    ((224, 326), (231, 327), (236, 329)),
    ((230, 331), (223, 333), (215, 335)),
], closed=False)
eye_r_squint = rig.path_from_cubics((293, 323), [
    ((284, 326), (277, 327), (272, 329)),
    ((278, 331), (285, 333), (293, 335)),
], closed=False)
mouth_warm = rig.path_from_cubics((245, 349), [((250, 344), (258, 344), (263, 349))], closed=False)

def drop_path(cx, cy, w=10.5, h=15.5):
    return rig.path_from_cubics((cx, cy - h * 0.62), [
        ((cx + w * 0.35, cy - h * 0.15), (cx + w * 0.62, cy + h * 0.08), (cx + w * 0.56, cy + h * 0.28)),
        ((cx + w * 0.48, cy + h * 0.54), (cx - w * 0.48, cy + h * 0.54), (cx - w * 0.56, cy + h * 0.28)),
        ((cx - w * 0.62, cy + h * 0.08), (cx - w * 0.35, cy - h * 0.15), (cx, cy - h * 0.62)),
    ], closed=True)

sweat_drop = drop_path(198, 304)
sweat_shine = rig.ellipse_path(195.8, 306, 1.4, 2.6, rot_deg=-14)
cheek_l = rig.ellipse_path(212, 342, 8.5, 4.8)
cheek_r = rig.ellipse_path(296, 342, 8.5, 4.8)

def build_lottie_meia_sombra():
    op = 120  # 4.0s @ 30fps seamless loop

    sun_rays_rot = rig.kf_1d([(0, 0.0, 0.0, 0.0, 1.0, 1.0), (120, 180.0)])
    sun_pulse = rig.kf_vec([(0,[98,98]),(20,[108,108]),(40,[98,98]),(60,[107,107]),(80,[98,98]),(100,[107,107]),(120,[98,98])])
    sun_glow_op = rig.kf_1d([(0,26),(20,46),(40,28),(60,44),(80,26),(100,44),(120,26)])

    body_rot = rig.kf_1d([(0,-1.5),(18,-3.5),(36,-2.5),(48,2.6),(68,-1.8),(88,2.0),(106,-1.5),(120,-1.5)])
    body_scale = rig.kf_vec([
        (0,[100,100]),(20,[102.5,97.5]),(38,[103.5,96.5]),
        (47,[97.0,103.5]),(56,[100.5,100.0]),(78,[99.0,101.2]),
        (100,[100.5,99.5]),(120,[100,100]),
    ])

    # Umbrella rotates cleanly right inside the gripped hand at (367, 292)!
    umb_rot = rig.kf_1d([
        (0,   12.0),
        (30,  12.0),
        (44, -31.0),
        (52, -28.0),
        (74, -25.0),
        (94, -30.0),
        (104,-28.0),
        (116, 12.0),
        (120, 12.0),
    ])

    # Folded canopy looks sleek & full-length down the pole (scale X=14%, Y=135%) -> pops open to (108%, 104%) -> settles (100%, 100%)!
    canopy_scale = rig.kf_vec([
        (0,   [14.0, 135.0]),
        (38,  [14.0, 135.0]),
        (46,  [108.0, 104.0]),
        (52,  [98.0, 99.0]),
        (57,  [100.0, 100.0]),
        (100, [100.0, 100.0]),
        (108, [14.0, 135.0]),
        (120, [14.0, 135.0]),
    ])

    shade_op = rig.kf_1d([(0,0),(41,0),(48,15),(100,15),(106,0),(120,0)])

    sweat_pos = rig.kf_vec([(0,[198,296]),(36,[198,326]),(42,[198,330]),(43,[198,296]),(120,[198,296])], is_pos=True)
    sweat_op = rig.kf_1d([(0,0),(6,100),(30,100),(40,0),(120,0)])

    squint_op = rig.kf_1d([(0,100),(42,100),(44,0),(107,0),(109,100),(120,100)])
    relief_op = rig.kf_1d([(0,0),(42,0),(44,100),(107,100),(109,0),(120,0)])

    daisy_rot = rig.kf_1d([(0,-10),(24,-15),(48,7),(72,-2),(94,6),(114,-10),(120,-10)])
    gshadow_scale = rig.kf_vec([(0,[80,80]),(40,[80,80]),(48,[94,88]),(100,[94,88]),(108,[80,80]),(120,[80,80])])

    # Layer stack (index 0 = FRONT/TOP):
    # Notice: Umbrella CANOPY is ON TOP (above cactus), while Umbrella POLE passes BEHIND the cactus & daisy (natural 3D over-the-shoulder look!),
    # and the Hand Grip sits cleanly ON TOP of the pole at (367, 292)!
    layers = [
        # 1. Umbrella Canopy (front/above!)
        rig.make_layer(1, "guarda_chuva_copa", op, [
            rig.shape_fill(umb_canopy_full, C_UMB_1, nm="u_bg_terra"),
            rig.shape_fill(umb_center_panel, C_UMB_2, nm="u_mid_cream"),
            rig.shape_fill(umb_right_panel, C_UMB_3, nm="u_right_teal"),
            rig.shape_stroke(umb_center_panel, rig.C_INK, 3.6, nm="u_seam1"),
            rig.shape_stroke(umb_canopy_full, rig.C_INK, 5.2, nm="u_outline"),
        ], anchor=(UX, APEX_Y), scale=canopy_scale, parent=18),

        # 2. Translucent partial shade right under canopy
        rig.make_layer(2, "meia_sombra_projetada", op, [
            rig.shape_fill(shade_cast, rig.C_INK, 100, nm="shade"),
        ], anchor=(UX, RIM_Y), opacity=shade_op, parent=18),

        # 3. Strong Radiant Sun (upper-left — ALWAYS visible!)
        rig.make_layer(3, "sol_raios", op, [
            rig.shape_stroke(r, rig.C_INK, 7.6, nm=f"rs_{i}") for i, r in enumerate(sun_rays)
        ] + [
            rig.shape_stroke(r, C_SUN_FILL, 4.2, nm=f"rf_{i}") for i, r in enumerate(sun_rays)
        ], anchor=(SUN_CX, SUN_CY), rot=sun_rays_rot, scale=sun_pulse),
        rig.make_layer(4, "sol_disco", op, [
            rig.shape_fill(sun_core, C_SUN_FILL, nm="s_fl"),
            rig.shape_fill(sun_inner_hi, C_SUN_INNER, 85, nm="s_hi"),
            rig.shape_stroke(sun_core, rig.C_INK, 4.4, nm="s_st"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse),
        rig.make_layer(5, "sol_halo", op, [
            rig.shape_fill(sun_glow, C_SUN_FILL, 100, nm="s_gl"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse, opacity=sun_glow_op),

        # 4. Sweat drop (during strong sun phase)
        rig.make_layer(6, "gota_suor", op, [
            rig.shape_fill(sweat_drop, C_SWEAT, nm="sw_fl"),
            rig.shape_fill(sweat_shine, rig.C_WHITE, 85, nm="sw_hi"),
            rig.shape_stroke(sweat_drop, rig.C_INK, 2.4, nm="sw_st"),
        ], anchor=(198, 304), pos=sweat_pos, opacity=sweat_op, parent=19),

        # 5. Daisy flower (cleanly IN FRONT of umbrella pole!)
        rig.make_layer(7, "flor", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, parent=19),

        # 6. Faces on pot
        rig.make_layer(8, "rosto_sol_forte", op, [
            rig.shape_stroke(eye_l_squint, rig.C_INK, 4.2, nm="sq_l"),
            rig.shape_stroke(eye_r_squint, rig.C_INK, 4.2, nm="sq_r"),
            rig.shape_stroke(mouth_warm, rig.C_INK, 4.2, nm="m_w"),
        ], anchor=(254, 336), opacity=squint_op, parent=19),
        rig.make_layer(9, "rosto_alivio_sombra", op, [
            rig.shape_fill(cheek_l, C_CHEEK, 55, nm="ch_l"),
            rig.shape_fill(cheek_r, C_CHEEK, 55, nm="ch_r"),
        ] + rig.SHAPES_FACE_HAPPY, anchor=(254, 336), opacity=relief_op, parent=19),

        # 7. Exact Mandu Core (Pot rim + Cactus + Pot body — cleanly IN FRONT of umbrella pole!)
        rig.make_layer(10, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=19),
        rig.make_layer(11, "cacto", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=19),
        rig.make_layer(12, "vaso", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=19),

        # 8. Hand grip ON TOP of the umbrella pole (locked 100% to (367, 292)!)
        rig.make_layer(13, "mao_segurando_cabo", op, [
            rig.shape_fill(hand_right_hold, rig.C_INK, nm="hand_grip"),
        ], anchor=(328, 326), parent=19),

        # 9. Umbrella Pole + Curved Handle (cleanly BEHIND cactus & daisy, held in right hand!)
        rig.make_layer(14, "guarda_chuva_cabo", op, [
            rig.shape_stroke(umb_pole, rig.C_INK, 8.6, nm="pole_st"),
            rig.shape_stroke(umb_pole, C_WOOD, 4.2, nm="pole_wood"),
            rig.shape_stroke(umb_hook, rig.C_INK, 8.6, nm="hook_st"),
            rig.shape_stroke(umb_hook, C_WOOD, 4.2, nm="hook_wood"),
        ], anchor=(UX, 292.0), parent=18),

        # 10. Arms
        rig.make_layer(15, "braco_dir_cabo", op, [
            rig.shape_stroke(arm_right_hold, rig.C_INK, 6.0, nm="arm_r"),
        ], anchor=(328, 326), parent=19),
        rig.make_layer(16, "braco_esq_cintura", op, [
            rig.shape_stroke(arm_left_hip, rig.C_INK, 6.0, nm="arm_l"),
        ], anchor=(178, 326), parent=19),

        # 11. Legs & transparent shadow
        rig.make_layer(17, "pernas", op, rig.SHAPES_LEGS_STAND, anchor=(256, 446), parent=20),
        rig.make_layer(21, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456), pos=(MASCOT_GROUND_X, 476), scale=gshadow_scale),

        # Null hierarchy
        rig.make_null(18, "guarda_chuva_ctrl", op, anchor=(UX, 292.0), rot=umb_rot, parent=19),
        rig.make_null(19, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, scale=body_scale, parent=20),
        rig.make_null(20, "mascote_root", op, anchor=(254, 446), pos=(MASCOT_GROUND_X, MASCOT_GROUND_Y), scale=(MASCOT_SCALE, MASCOT_SCALE)),
    ]

    return {
        "v": "5.12.2", "fr": 30, "ip": 0, "op": op, "w": 512, "h": 512,
        "nm": "Kaktu_Mascote_Meia_Sombra", "ddd": 0, "assets": [], "layers": layers,
    }

hs_data = build_lottie_meia_sombra()
with open(LOTTIE_HALF_SHADE, "w", encoding="utf-8") as f:
    json.dump(hs_data, f, separators=(",", ":"))

inds = {l["ind"] for l in hs_data["layers"]}
for l in hs_data["layers"]:
    if "parent" in l:
        assert l["parent"] in inds
    for k in ["ind", "ty", "nm", "ks", "ip", "op", "st", "sr"]:
        assert k in l
    for k in ["o", "r", "p", "a", "s"]:
        assert k in l["ks"]

print(f"Wrote polished {LOTTIE_HALF_SHADE} ({os.path.getsize(LOTTIE_HALF_SHADE):,} bytes) - VALID! layers={len(hs_data['layers'])}, assets=0")
rig.render_lottie_strip(hs_data, [0, 22, 46, 72, 106], os.path.join(VERIFY_DIR, "lottie_meia_sombra_strip.png"))

# Update kaktu_preview.html to include ALL 6 animations!
def load_j(fn):
    with open(os.path.join(OUT_PROJECT, fn), "r", encoding="utf-8") as f:
        return json.load(f)

with open(rig.LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js_code = f.read()

all_anims = [
    ("anim-half", "1. Meia-Sombra (Guarda-Chuva)", "kaktu_meia_sombra.json · Loop 4,0s", "kaktu_meia_sombra.json"),
    ("anim-sun", "2. Sol Pleno (Óculos Escuros)", "kaktu_sol_pleno.json · Loop 2,4s", "kaktu_sol_pleno.json"),
    ("anim-kpop", "3. Coração Coreano (K-Pop / Like)", "kaktu_coracao_kpop.json · Loop 2,4s", "kaktu_coracao_kpop.json"),
    ("anim-thirsty", "4. Com Sede Pedindo Água (Regar)", "kaktu_sede_agua.json · Loop 2,4s", "kaktu_sede_agua.json"),
    ("anim-wave", "5. Boas-Vindas Acenando", "kaktu_aceno.json · Loop 2,0s", "kaktu_aceno.json"),
    ("anim-load", "6. Pulinho de Loading", "kaktu_loading.json · Loop 1,4s", "kaktu_loading.json"),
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
<title>Mascote Mandu (Kaktu) — 6 Animações Lottie</title>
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
      <h1>🌵 Mascote Mandu (Kaktu) — 6 Animações Lottie Prontas</h1>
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
print("Updated kaktu_preview.html with all 6 animations!")
