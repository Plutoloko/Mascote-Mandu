import glob
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import flores_skins as fs

REPO = r"C:\Users\Plutox\.gemini\antigravity\scratch\mascote_espinhos"
RIG_SVG = os.path.join(REPO, "rig", "mascote_kaktu_rig.svg")
SKINS_DIR = os.path.join(REPO, "rig", "skins")
FLORES_SVG_DIR = os.path.join(SKINS_DIR, "flores")
CATALOG_JSON = os.path.join(SKINS_DIR, "flores_catalogo.json")
VERIFY_DIR = fs.VERIFY_DIR
LOTTIE_JS = os.path.join(VERIFY_DIR, "lottie.min.js")

os.makedirs(FLORES_SVG_DIR, exist_ok=True)

# 1. Export modular flower skin pack (flores_catalogo.json + individual SVGs)
catalog = {
    "version": "1.0",
    "slot_layer_name": "flor",
    "anchor": [fs.DAISY_CX, fs.DAISY_CY],
    "artboard": [512, 512],
    "default_skin": "mandacaru_original",
    "skins": [],
}

default_svg_els = None
default_lottie_shapes = None

for sk in fs.FLOWER_SKINS:
    svg_els, lottie_shapes = sk["geom"]()
    if sk["id"] == "mandacaru_original":
        default_svg_els = svg_els
        default_lottie_shapes = lottie_shapes

    # Save standalone SVG (cropped viewBox for crisp GitHub preview, exact 512x512 coordinates inside <g id="flor">)
    svg_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="240 61 120 120" width="240" height="240">\n'
        f'  <title>Mandu Skin - {sk["name"]}</title>\n'
        '  <g id="flor">\n'
        + ("\n".join(svg_els) + "\n" if svg_els else "")
        + '  </g>\n'
        '</svg>\n'
    )
    svg_path = os.path.join(FLORES_SVG_DIR, f'{sk["id"]}.svg')
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_doc)

    catalog["skins"].append({
        "id": sk["id"],
        "name": sk["name"],
        "emoji": sk["emoji"],
        "desc": sk["desc"],
        "swatch": sk["swatch"],
        "accent": sk["accent"],
        "svg_file": f'rig/skins/flores/{sk["id"]}.svg',
        "shapes": lottie_shapes,
    })

with open(CATALOG_JSON, "w", encoding="utf-8") as f:
    json.dump(catalog, f, separators=(",", ":"), ensure_ascii=False)

print(f"Exported {len(catalog['skins'])} flower skins to {CATALOG_JSON} ({os.path.getsize(CATALOG_JSON)/1024:.1f} KB)")

# 2. Update rig/mascote_kaktu_rig.svg <g id="flor">...</g>
with open(RIG_SVG, "r", encoding="utf-8") as f:
    rig_txt = f.read()

new_flor_group = '    <g id="flor">\n' + "\n".join(default_svg_els) + '\n    </g>'
rig_updated, n_sub = re.subn(r'    <g id="flor">.*?</g>', new_flor_group, rig_txt, flags=re.DOTALL)
assert n_sub == 1, f"Expected 1 <g id='flor'> in rig SVG, replaced {n_sub}"
with open(RIG_SVG, "w", encoding="utf-8") as f:
    f.write(rig_updated)
print(f"Updated {RIG_SVG} with exact Mandacaru flower!")

# 3. Update ALL 9 Lottie JSON files under lottie/
lottie_files = sorted(glob.glob(os.path.join(REPO, "lottie", "**", "*.json"), recursive=True))
assert len(lottie_files) == 9, f"Expected 9 Lottie files, found {len(lottie_files)}"

print("\nUpdating all 9 Lottie animations:")
for lf in lottie_files:
    with open(lf, "r", encoding="utf-8") as f:
        data = json.load(f)

    found = False
    old_nm = None
    anchor_val = None
    for layer in data.get("layers", []):
        nm = layer.get("nm", "")
        if nm in ("flor", "flor_murchinha"):
            old_nm = nm
            layer["nm"] = "flor"
            layer["shapes"] = default_lottie_shapes
            anchor_val = layer.get("ks", {}).get("a", {}).get("k")
            found = True
            break

    assert found, f"Flower layer not found in {lf}!"
    assert data.get("assets") == [], f"Assets not empty in {lf}!"

    with open(lf, "w", encoding="utf-8") as f:
        json.dump(data, f, separators=(",", ":"), ensure_ascii=False)

    rel = os.path.relpath(lf, REPO).replace("\\", "/")
    kb = os.path.getsize(lf) / 1024.0
    renamed = f" (renamed '{old_nm}' -> 'flor')" if old_nm != "flor" else ""
    print(f"  [OK] {rel:42s} {kb:5.1f} KB | anchor={anchor_val}{renamed}")

# 4. Live Lottie-web visual verification: 4 flower skins swapped dynamically onto kaktu_aceno + 2 other animations!
with open(LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js_code = f.read()

aceno_path = os.path.join(REPO, "lottie", "interacoes", "kaktu_aceno.json")
sol_path = os.path.join(REPO, "lottie", "luminosidade", "kaktu_sol_pleno.json")
sede_path = os.path.join(REPO, "lottie", "cuidados", "kaktu_sede_agua.json")

with open(aceno_path, "r", encoding="utf-8") as f:
    aceno_json = json.load(f)
with open(sol_path, "r", encoding="utf-8") as f:
    sol_json = json.load(f)
with open(sede_path, "r", encoding="utf-8") as f:
    sede_json = json.load(f)

def clone_with_skin(anim_data, skin_id):
    cloned = json.loads(json.dumps(anim_data))
    sk_shapes = next(s["shapes"] for s in catalog["skins"] if s["id"] == skin_id)
    for lyr in cloned["layers"]:
        if lyr.get("nm") == "flor":
            lyr["shapes"] = sk_shapes
            break
    return cloned

cases = [
    ("Aceno - Mandacaru Original", clone_with_skin(aceno_json, "mandacaru_original"), 20),
    ("Aceno - Hibisco Rosa", clone_with_skin(aceno_json, "hibisco_rosa"), 20),
    ("Aceno - Girassol", clone_with_skin(aceno_json, "girassol"), 20),
    ("Aceno - Orquidea Lilas", clone_with_skin(aceno_json, "orquidea_roxa"), 20),
    ("Sol Pleno - Mandacaru", clone_with_skin(sol_json, "mandacaru_original"), 45),
    ("Sede/Agua - Mandacaru", clone_with_skin(sede_json, "mandacaru_original"), 30),
]

html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
body{{margin:0;padding:18px;background:#F4F8F7;font-family:sans-serif;display:grid;grid-template-columns:repeat(3,270px);gap:16px;width:878px;height:620px;box-sizing:border-box;}}
.card{{background:#FFF;border:1px solid #DCE8E5;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;}}
.box{{width:240px;height:240px;}}
.lbl{{margin-top:6px;font-size:13px;font-weight:700;color:#111617;}}
</style></head><body>
{"".join(f'<div class="card"><div class="box" id="b{i}"></div><div class="lbl">{title}</div></div>' for i, (title, _, _) in enumerate(cases))}
<script>{lottie_js_code}</script>
<script>
const CASES = {json.dumps([(d, fr) for _, d, fr in cases])};
CASES.forEach(([data, fr], idx) => {{
  const anim = lottie.loadAnimation({{
    container: document.getElementById('b' + idx),
    renderer: 'svg',
    loop: false,
    autoplay: false,
    animationData: data
  }});
  anim.goToAndStop(fr, true);
}});
</script></body></html>"""

qa_html = os.path.join(VERIFY_DIR, "qa_modular_flowers_lottie.html")
qa_png = os.path.join(VERIFY_DIR, "qa_modular_flowers_lottie.png")
with open(qa_html, "w", encoding="utf-8") as f:
    f.write(html)

edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
subprocess.run([edge, "--headless=new", "--disable-gpu", f"--screenshot={qa_png}", "--window-size=878,620", "--hide-scrollbars", f"file:///{qa_html.replace(os.sep, '/')}"], check=True, capture_output=True)
print(f"\nRendered Lottie-web QA sheet: {qa_png}")
