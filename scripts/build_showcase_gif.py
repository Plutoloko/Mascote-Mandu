import json
import os
import subprocess
from PIL import Image

PROJ = r"C:\Users\Plutox\.gemini\antigravity\scratch\mascote_espinhos"
VERIFY_DIR = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\rig_verify"
LOTTIE_JS = os.path.join(VERIFY_DIR, "lottie.min.js")
GIF_OUT = os.path.join(PROJ, "rig", "mandu_showcase.gif")
FRAMES_DIR = os.path.join(VERIFY_DIR, "gif_frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

ITEMS = [
    ("Sol Pleno",         "lottie/luminosidade/kaktu_sol_pleno.json"),
    ("Meia-Sombra",       "lottie/luminosidade/kaktu_meia_sombra.json"),
    ("Luz Indireta",      "lottie/luminosidade/kaktu_luz_indireta.json"),
    ("Sombra / Leitura",  "lottie/luminosidade/kaktu_sombra.json"),
    ("Rega / Sede",       "lottie/cuidados/kaktu_sede_agua.json"),
    ("Troca de Vaso",     "lottie/cuidados/kaktu_troca_vaso.json"),
    ("Boas-Vindas",       "lottie/interacoes/kaktu_aceno.json"),
    ("Like K-Pop",        "lottie/interacoes/kaktu_coracao_kpop.json"),
    ("Loading",           "lottie/interacoes/kaktu_loading.json"),
]

with open(LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js = f.read()

payloads = []
for label, rel in ITEMS:
    with open(os.path.join(PROJ, rel.replace("/", os.sep)), "r", encoding="utf-8") as f:
        d = json.load(f)
    payloads.append({"label": label, "op": d["op"], "data": d})

# Single HTML renderer that jumps all 9 animations to normalized phase ?u=0..1!
W, H = 720, 756
html_path = os.path.join(FRAMES_DIR, "grid_render.html")
tiles_html = "\n".join([
    f'<div class="tile"><div class="stage" id="s{i}"></div><div class="lbl">{p["label"]}</div></div>'
    for i, p in enumerate(payloads)
])

html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"/><style>
*{{box-sizing:border-box;margin:0;padding:0;}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#F7FAF9;font-family:"Segoe UI",sans-serif;padding:12px;}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;width:100%;height:100%;}}
.tile{{background:#FFFFFF;border:1.5px solid #DCE5E3;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:6px;}}
.stage{{width:196px;height:196px;}}
.lbl{{font-size:13px;font-weight:700;color:#142220;margin-top:2px;}}
</style></head><body>
<div class="grid">{tiles_html}</div>
<script>{lottie_js}</script>
<script>
const P = {json.dumps(payloads, separators=(",", ":"))};
const u = parseFloat(new URLSearchParams(location.search).get('u') || '0');
P.forEach((p, i) => {{
  const a = lottie.loadAnimation({{
    container: document.getElementById('s' + i),
    renderer: 'svg', loop: false, autoplay: false, animationData: p.data
  }});
  const fr = (u * p.op) % p.op;
  a.goToAndStop(fr, true);
}});
</script>
</body></html>"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
N_GIF = 24  # 24 frames @ 8 fps = 3.0s crisp animated 3x3 showcase loop!
pil_frames = []
base_url = f"file:///{html_path.replace(os.sep, '/')}"

for idx in range(N_GIF):
    u = idx / float(N_GIF)
    out_png = os.path.join(FRAMES_DIR, f"gf_{idx:02d}.png")
    subprocess.run([
        edge, "--headless=new", "--disable-gpu",
        f"--screenshot={out_png}",
        f"--window-size={W},{H}",
        "--hide-scrollbars",
        f"{base_url}?u={u:.5f}"
    ], check=True, capture_output=True)
    im = Image.open(out_png).convert("RGB").resize((660, 693), Image.Resampling.LANCZOS)
    pil_frames.append(im.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))

pil_frames[0].save(
    GIF_OUT,
    save_all=True,
    append_images=pil_frames[1:],
    duration=125,  # 8 fps -> 3.0s loop
    loop=0,
    optimize=True,
)
print(f"Wrote animated 3x3 showcase GIF: {GIF_OUT} ({os.path.getsize(GIF_OUT)/1024:.1f} KB)")
