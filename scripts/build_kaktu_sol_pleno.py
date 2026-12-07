import json
import math
import os
import sys

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig

OUT_PROJECT = rig.OUT_PROJECT
VERIFY_DIR = rig.VERIFY_DIR
LOTTIE_SUN = os.path.join(OUT_PROJECT, "kaktu_sol_pleno.json")

# Brand-matched sunny accent colors
C_SUN_FILL = "#F7AC16"
C_SUN_INNER = "#FFD25A"
C_LENS = "#1D2628"
C_LENS_SHINE = "#FFFFFF"
C_SPARKLE = "#F7AC16"

# ==============================================================================
# NEW VECTOR SHAPES FOR "SOL PLENO" (100% same Kaktu cartoon vector style!)
# ==============================================================================

# 1. BOTH ARMS ON HIPS ("bracinho na cintura" — symmetrical proud superhero/sunbathing pose!)
arm_left_hip = rig.path_from_cubics((178, 326), [
    ((154, 338), (148, 356), (158, 369)),
    ((166, 378), (180, 378), (190, 375)),
], closed=False)

arm_right_hip = rig.path_from_cubics((328, 326), [
    ((352, 338), (358, 356), (348, 369)),
    ((340, 378), (326, 378), (316, 375)),
], closed=False)

# 2. COOL KAWAII SUNGLASSES ON POT FACE (centered around y=327, x=254!)
# Wayfarer-cute rounded dark lenses sitting right over where the eyes are (226, 328) & (282, 328)
sunglass_lens_l = rig.path_from_cubics((206, 319), [
    ((214, 317), (236, 317), (244, 320)),
    ((246, 328), (242, 340), (225, 340)),
    ((208, 340), (204, 328), (206, 319)),
], closed=True)

sunglass_lens_r = rig.path_from_cubics((264, 320), [
    ((272, 317), (294, 317), (302, 319)),
    ((304, 328), (300, 340), (283, 340)),
    ((266, 340), (262, 328), (264, 320)),
], closed=True)

# Top frame bridge + sleek side arms hugging the pot
sunglass_bridge = rig.path_from_cubics((243, 322), [((249, 319), (259, 319), (265, 322))], closed=False)
sunglass_temple_l = rig.path_from_cubics((206, 321), [((198, 321), (192, 322), (186, 323))], closed=False)
sunglass_temple_r = rig.path_from_cubics((302, 321), [((310, 321), (316, 322), (322, 323))], closed=False)

# Crisp diagonal lens shine bars (two sleek white reflections on each lens!)
shine_l1 = rig.poly_path([(214, 322), (220, 322), (213, 336), (208, 336)], closed=True)
shine_l2 = rig.poly_path([(224, 322), (227, 322), (220, 336), (217, 336)], closed=True)
shine_r1 = rig.poly_path([(272, 322), (278, 322), (271, 336), (266, 336)], closed=True)
shine_r2 = rig.poly_path([(282, 322), (285, 322), (278, 336), (275, 336)], closed=True)

# Big joyful proud grin beneath the sunglasses!
mouth_proud_open = rig.path_from_cubics((238, 348), [
    ((248, 347), (260, 347), (270, 348)),
    ((270, 366), (238, 366), (238, 348)),
], closed=True)
mouth_proud_tongue = rig.path_from_cubics((245, 359), [
    ((251, 355), (257, 355), (263, 359)),
    ((259, 365), (249, 365), (245, 359)),
], closed=True)

# 3. RADIANT FULL SUN IN UPPER-LEFT CORNER (cx=86, cy=80 — totally clear of left cactus arm!)
SUN_CX, SUN_CY = 86.0, 80.0
sun_glow = rig.ellipse_path(SUN_CX, SUN_CY, 44.0, 44.0)
sun_core = rig.ellipse_path(SUN_CX, SUN_CY, 25.0, 25.0)
sun_inner_hi = rig.ellipse_path(SUN_CX - 4.0, SUN_CY - 4.0, 17.5, 17.5)

# 8 cute rounded-stroke sun rays radiating from (SUN_CX, SUN_CY)
sun_rays = []
for k in range(8):
    ang = math.radians(k * 45.0)
    ca, sa = math.cos(ang), math.sin(ang)
    r0 = 33.5
    r1 = 44.5 if (k % 2 == 0) else 41.0
    p0 = (SUN_CX + ca * r0, SUN_CY + sa * r0)
    p1 = (SUN_CX + ca * r1, SUN_CY + sa * r1)
    sun_rays.append(rig.poly_path([p0, p1], closed=False))

# Cute 4-point sparkle stars
def sparkle_path(cx, cy, r=9.0, inner=2.5):
    pts = [
        (cx, cy - r), (cx + inner, cy - inner),
        (cx + r, cy), (cx + inner, cy + inner),
        (cx, cy + r), (cx - inner, cy + inner),
        (cx - r, cy), (cx - inner, cy - inner),
    ]
    return rig.poly_path(pts, closed=True)


# ==============================================================================
# BUILD LOTTIE ANIMATION: kaktu_sol_pleno.json (2.4s @ 30fps, 72 frames, loop!)
# ==============================================================================
def build_lottie_sol_pleno():
    op = 72  # 2.4s seamless loop

    # Proud "enchendo o peito" breathing & basking in the sun!
    # Inhales deeply (stands tall + puffs chest out: scale [103.5, 105.5], slight confident lean back/up),
    # holds proudly for a beat basking in warmth, exhales smoothly!
    body_scale = rig.kf_vec([
        (0,  [100.0, 100.0]),
        (16, [104.0, 105.5]),   # proud deep chest puff!
        (28, [103.0, 104.5]),   # basking happily at peak
        (42, [99.5, 99.0]),     # relaxed exhale
        (56, [103.5, 104.5]),   # second proud little puff
        (72, [100.0, 100.0]),
    ])

    body_pos = rig.kf_vec([
        (0,  [254, 396]),
        (16, [254, 391]),       # rises proudly as chest puffs!
        (28, [254, 392]),
        (42, [254, 397]),
        (56, [254, 392]),
        (72, [254, 396]),
    ], is_pos=True)

    # Very upright, subtle confident sway (-1.6° to +2.0°)
    body_rot = rig.kf_1d([
        (0,  -1.2),
        (18,  2.2),
        (36, -1.6),
        (54,  1.8),
        (72, -1.2),
    ])

    # Subtle arms-on-hips elbow flex synced with chest puff!
    arm_l_rot = rig.kf_1d([
        (0,  0.0),
        (16, 4.5),
        (42, -1.5),
        (56, 3.5),
        (72, 0.0),
    ])
    arm_r_rot = rig.kf_1d([
        (0,  0.0),
        (16, -4.5),
        (42, 1.5),
        (56, -3.5),
        (72, 0.0),
    ])

    # Sunglasses cool little nod + glint pulse!
    shine_op = rig.kf_1d([
        (0,  45),
        (14, 95),
        (24, 50),
        (48, 45),
        (58, 95),
        (72, 45),
    ])

    # Daisy flower basking happily in the sun (opens/sways gently!)
    daisy_rot = rig.kf_1d([
        (0,  -3.0),
        (18,  8.0),
        (36, -4.0),
        (54,  7.0),
        (72, -3.0),
    ])
    daisy_scale = rig.kf_vec([
        (0,  [100, 100]),
        (18, [105, 105]),
        (42, [100, 100]),
        (56, [104, 104]),
        (72, [100, 100]),
    ])

    # Sun rays rotate seamlessly by 90 degrees over 72 frames (4-fold symmetry of alternating rays -> 100% seamless loop!)
    sun_rays_rot = rig.kf_1d([
        (0,  0.0, 0.0, 0.0, 1.0, 1.0),   # linear constant rotation!
        (72, 90.0),
    ])
    sun_pulse = rig.kf_vec([
        (0,  [97, 97]),
        (18, [105, 105]),
        (36, [97, 97]),
        (54, [105, 105]),
        (72, [97, 97]),
    ])
    sun_glow_op = rig.kf_1d([
        (0,  22),
        (18, 40),
        (36, 22),
        (54, 40),
        (72, 22),
    ])

    # Sparkles twinkling around the sunbathing mascot!
    sp1_s = rig.kf_vec([(0,[0,0]),(10,[115,115]),(22,[0,0]),(46,[0,0]),(56,[105,105]),(68,[0,0]),(72,[0,0])])
    sp2_s = rig.kf_vec([(0,[60,60]),(12,[0,0]),(26,[0,0]),(38,[110,110]),(52,[0,0]),(72,[60,60])])

    layers = [
        # 1. Twinkling golden sparkles (solar energy!)
        rig.make_layer(1, "brilho_sol_1", op, [rig.shape_fill(sparkle_path(418, 170, 10.0, 2.8), C_SPARKLE)], anchor=(418, 170), scale=sp1_s),
        rig.make_layer(2, "brilho_sol_2", op, [rig.shape_fill(sparkle_path(168, 90, 8.0, 2.2), C_SUN_INNER)], anchor=(168, 90), scale=sp2_s),

        # 2. Radiant Full Sun (upper-left corner!)
        rig.make_layer(3, "sol_raios", op, [
            rig.shape_stroke(r, rig.C_INK, 7.6, nm=f"ray_st_{i}") for i, r in enumerate(sun_rays)
        ] + [
            rig.shape_stroke(r, C_SUN_FILL, 4.2, nm=f"ray_fl_{i}") for i, r in enumerate(sun_rays)
        ], anchor=(SUN_CX, SUN_CY), rot=sun_rays_rot, scale=sun_pulse),
        rig.make_layer(4, "sol_disco", op, [
            rig.shape_fill(sun_core, C_SUN_FILL, nm="s_fl"),
            rig.shape_fill(sun_inner_hi, C_SUN_INNER, 85, nm="s_hi"),
            rig.shape_stroke(sun_core, rig.C_INK, 4.4, nm="s_st"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse),
        rig.make_layer(5, "sol_brilho_suave", op, [
            rig.shape_fill(sun_glow, C_SUN_FILL, 100, nm="s_glow"),
        ], anchor=(SUN_CX, SUN_CY), scale=sun_pulse, opacity=sun_glow_op),

        # 3. Daisy flower (child of body null ind=14)
        rig.make_layer(6, "flor", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, scale=daisy_scale, parent=14),

        # 4. Sunglasses glint highlight (animated sheen!)
        rig.make_layer(7, "oculos_brilho", op, [
            rig.shape_fill(shine_l1, C_LENS_SHINE, 100, nm="sh_l1"),
            rig.shape_fill(shine_l2, C_LENS_SHINE, 100, nm="sh_l2"),
            rig.shape_fill(shine_r1, C_LENS_SHINE, 100, nm="sh_r1"),
            rig.shape_fill(shine_r2, C_LENS_SHINE, 100, nm="sh_r2"),
        ], anchor=(254, 329), opacity=shine_op, parent=14),

        # 5. Cool Sunglasses + Proud Happy Grin!
        rig.make_layer(8, "rosto_oculos_sol", op, [
            rig.shape_stroke(sunglass_temple_l, rig.C_INK, 4.4, nm="tmp_l"),
            rig.shape_stroke(sunglass_temple_r, rig.C_INK, 4.4, nm="tmp_r"),
            rig.shape_stroke(sunglass_bridge, rig.C_INK, 4.6, nm="bridge"),
            rig.shape_fill(sunglass_lens_l, C_LENS, nm="lens_l"),
            rig.shape_stroke(sunglass_lens_l, rig.C_INK, 3.8, nm="lens_l_st"),
            rig.shape_fill(sunglass_lens_r, C_LENS, nm="lens_r"),
            rig.shape_stroke(sunglass_lens_r, rig.C_INK, 3.8, nm="lens_r_st"),
            rig.shape_fill(mouth_proud_open, rig.C_INK, nm="mouth_bg"),
            rig.shape_fill(mouth_proud_tongue, rig.C_TONGUE, nm="tongue"),
            rig.shape_stroke(mouth_proud_open, rig.C_INK, 2.8, nm="mouth_st"),
        ], anchor=(254, 340), parent=14),

        # 6. Pot rim + Cactus + Pot body (exact shared rig!)
        rig.make_layer(9, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=14),
        rig.make_layer(10, "cacto", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=14),
        rig.make_layer(11, "vaso", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=14),

        # 7. BOTH arms proudly on hips!
        rig.make_layer(12, "braco_esq_cintura", op, [
            rig.shape_stroke(arm_left_hip, rig.C_INK, 6.2, nm="arm_l"),
        ], anchor=(178, 326), rot=arm_l_rot, parent=14),
        rig.make_layer(13, "braco_dir_cintura", op, [
            rig.shape_stroke(arm_right_hip, rig.C_INK, 6.2, nm="arm_r"),
        ], anchor=(328, 326), rot=arm_r_rot, parent=14),

        # 8. Standing upright legs + transparent dark-alpha shadow
        rig.make_layer(15, "pernas", op, rig.SHAPES_LEGS_STAND, anchor=(256, 446)),
        rig.make_layer(16, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456)),

        # 9. Body controller Null
        rig.make_null(14, "corpo_ctrl", op, anchor=(254, 396), pos=body_pos, rot=body_rot, scale=body_scale),
    ]

    return {
        "v": "5.12.2", "fr": 30, "ip": 0, "op": op, "w": 512, "h": 512,
        "nm": "Kaktu_Mascote_Sol_Pleno", "ddd": 0, "assets": [], "layers": layers,
    }

sun_data = build_lottie_sol_pleno()
with open(LOTTIE_SUN, "w", encoding="utf-8") as f:
    json.dump(sun_data, f, separators=(",", ":"))

# Schema validation
inds = {l["ind"] for l in sun_data["layers"]}
for l in sun_data["layers"]:
    if "parent" in l:
        assert l["parent"] in inds, f"Missing parent {l['parent']}"
    for k in ["ind", "ty", "nm", "ks", "ip", "op", "st", "sr"]:
        assert k in l
    for k in ["o", "r", "p", "a", "s"]:
        assert k in l["ks"]

print(f"Wrote {LOTTIE_SUN} ({os.path.getsize(LOTTIE_SUN):,} bytes) - VALID! layers={len(sun_data['layers'])}, assets=0")

# Render real lottie-web keyframe strip via headless Edge!
rig.render_lottie_strip(sun_data, [0, 16, 28, 42, 56], os.path.join(VERIFY_DIR, "lottie_sol_pleno_strip.png"))
print("Rendered real lottie-web verification strip!")

# Update kaktu_preview.html to include ALL 5 animations!
def load_j(fn):
    with open(os.path.join(OUT_PROJECT, fn), "r", encoding="utf-8") as f:
        return json.load(f)

with open(rig.LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js_code = f.read()

all_anims = [
    ("anim-sun", "1. Sol Pleno (Óculos Escuros)", "kaktu_sol_pleno.json · Loop 2,4s", "kaktu_sol_pleno.json"),
    ("anim-kpop", "2. Coração Coreano (K-Pop / Like)", "kaktu_coracao_kpop.json · Loop 2,4s", "kaktu_coracao_kpop.json"),
    ("anim-thirsty", "3. Com Sede Pedindo Água (Regar)", "kaktu_sede_agua.json · Loop 2,4s", "kaktu_sede_agua.json"),
    ("anim-wave", "4. Boas-Vindas Acenando", "kaktu_aceno.json · Loop 2,0s", "kaktu_aceno.json"),
    ("anim-load", "5. Pulinho de Loading", "kaktu_loading.json · Loop 1,4s", "kaktu_loading.json"),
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
<title>Mascote Kaktu — 5 Animações Lottie</title>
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
      <h1>🌵 Mascote Kaktu — 5 Animações Lottie Prontas</h1>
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
print("Updated kaktu_preview.html with all 5 animations!")
