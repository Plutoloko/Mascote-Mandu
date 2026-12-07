"""
Fabrica do Mandu — Compilador de Receitas Curtas -> Lottie (.json) 100% Vetorial.
Roda localmente no seu PC com Python puro (zero dependencias externas, zero tokens!).

Uso no PowerShell:
    python fabrica/motor_mandu.py
    python fabrica/motor_mandu.py --force
"""
import argparse
import hashlib
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

RECIPES_PATH = os.path.join(SCRIPT_DIR, "receitas.json")
OUT_DIR = os.path.join(REPO_ROOT, "lottie", "fabrica")
PREVIEW_HTML = os.path.join(SCRIPT_DIR, "preview_fabrica.html")
CACHE_PATH = os.path.join(SCRIPT_DIR, ".cache_receitas.json")


def build_motion_tracks(movimento, op):
    """Retorna curvas suaves de transformacao (corpo, cacto, flor, bracos, pernas, sombra)."""
    h = op // 2
    q1 = op // 4
    q3 = (3 * op) // 4

    # Defaults suaves (respiracao natural)
    root_pos = [256.0, 456.0]
    root_scale = mp.kf_vec([(0, [100, 100]), (h, [101.5, 98.5]), (op, [100, 100])])
    root_rot = 0
    cactus_rot = mp.kf_1d([(0, -1.6), (h, 1.6), (op, -1.6)])
    flower_rot = mp.kf_1d([(0, -5), (q1, 6), (h, -5), (q3, 6), (op, -5)])
    arm_l_rot = mp.kf_1d([(0, -3), (h, 4), (op, -3)])
    arm_r_rot = mp.kf_1d([(0, 3), (h, -4), (op, 3)])
    shadow_scale = mp.kf_vec([(0, [100, 100]), (h, [102, 100]), (op, [100, 100])])
    leg_style = "neutro"

    if movimento == "acenar":
        arm_r_rot = mp.kf_1d([(0, -6), (op // 5, 14), (2 * op // 5, -14), (3 * op // 5, 14), (4 * op // 5, -12), (op, -6)])
        cactus_rot = mp.kf_1d([(0, -2.0), (h, 2.5), (op, -2.0)])

    elif movimento == "pular":
        leg_style = "pulando"
        # Escala 92% e base 464 para nunca cortar o topo no auge do pulo!
        root_pos = mp.kf_vec([
            (0, [256, 464]),
            (op // 5, [256, 466]),
            (h, [256, 424]),
            (4 * op // 5, [256, 466]),
            (op, [256, 464]),
        ], is_pos=True)
        root_scale = mp.kf_vec([
            (0, [92, 92]),
            (op // 5, [99, 84]),
            (h, [88, 97]),
            (4 * op // 5, [99, 85]),
            (op, [92, 92]),
        ])
        arm_l_rot = mp.kf_1d([(0, 0), (h, -16), (op, 0)])
        arm_r_rot = mp.kf_1d([(0, 0), (h, 16), (op, 0)])
        shadow_scale = mp.kf_vec([(0, [100, 100]), (op // 5, [108, 100]), (h, [68, 72]), (4 * op // 5, [108, 100]), (op, [100, 100])])

    elif movimento == "flutuar":
        leg_style = "lotus"
        root_pos = mp.kf_vec([(0, [256, 444]), (h, [256, 424]), (op, [256, 444])], is_pos=True)
        root_scale = [96, 96]
        cactus_rot = mp.kf_1d([(0, -1.2), (h, 1.2), (op, -1.2)])
        flower_rot = mp.kf_1d([(0, -3), (h, 4), (op, -3)])
        shadow_scale = mp.kf_vec([(0, [88, 90]), (h, [70, 74]), (op, [88, 90])])

    elif movimento == "comemorar":
        root_pos = mp.kf_vec([(0, [256, 462]), (q1, [256, 444]), (h, [256, 462]), (q3, [256, 444]), (op, [256, 462])], is_pos=True)
        root_scale = mp.kf_vec([(0, [94, 94]), (q1, [91, 98]), (h, [98, 90]), (q3, [91, 98]), (op, [94, 94])])
        root_rot = mp.kf_1d([(0, -3), (q1, 3), (h, -3), (q3, 3), (op, -3)])
        arm_l_rot = mp.kf_1d([(0, -14), (q1, 10), (h, -14), (q3, 10), (op, -14)])
        arm_r_rot = mp.kf_1d([(0, 14), (q1, -10), (h, 14), (q3, -10), (op, 14)])
        flower_rot = mp.kf_1d([(0, -10), (q1, 10), (h, -10), (q3, 10), (op, -10)])
        shadow_scale = mp.kf_vec([(0, [100, 100]), (q1, [82, 85]), (h, [102, 100]), (q3, [82, 85]), (op, [100, 100])])

    elif movimento == "dancar":
        root_rot = mp.kf_1d([(0, -5), (q1, 0), (h, 5), (q3, 0), (op, -5)])
        root_scale = mp.kf_vec([(0, [96, 98]), (q1, [102, 93]), (h, [96, 98]), (q3, [102, 93]), (op, [96, 98])])
        cactus_rot = mp.kf_1d([(0, 4), (h, -4), (op, 4)])
        arm_l_rot = mp.kf_1d([(0, -16), (h, 16), (op, -16)])
        arm_r_rot = mp.kf_1d([(0, 16), (h, -16), (op, 16)])
        flower_rot = mp.kf_1d([(0, -12), (h, 12), (op, -12)])

    elif movimento == "tremer":
        steps = 12
        pts = [(int(i * op / steps), -2.8 if i % 2 == 0 else 2.8) for i in range(steps)] + [(op, -2.8)]
        root_rot = mp.kf_1d(pts)
        root_scale = mp.kf_vec([(0, [100, 100]), (h, [98, 102]), (op, [100, 100])])

    elif movimento == "dormir":
        root_scale = mp.kf_vec([(0, [100, 100]), (h, [103, 96]), (op, [100, 100])])
        cactus_rot = mp.kf_1d([(0, -1.0), (h, 1.8), (op, -1.0)])
        flower_rot = mp.kf_1d([(0, -2), (h, 3), (op, -2)])
        arm_l_rot = mp.kf_1d([(0, -1), (h, 2), (op, -1)])
        arm_r_rot = mp.kf_1d([(0, 1), (h, -2), (op, 1)])

    return {
        "root_pos": root_pos, "root_scale": root_scale, "root_rot": root_rot,
        "cactus_rot": cactus_rot, "flower_rot": flower_rot,
        "arm_l_rot": arm_l_rot, "arm_r_rot": arm_r_rot,
        "shadow_scale": shadow_scale, "leg_style": leg_style,
    }


def compile_recipe(recipe, flower_catalog):
    """Compila 1 receita curta (10 linhas) em um documento Lottie v5.12.2 completo!"""
    nome = recipe["nome"]
    dur_s = float(recipe.get("duracao_s", 2.4))
    op = max(24, int(round(dur_s * 30)))

    olhos = recipe.get("olhos", "normal")
    boca = recipe.get("boca", "sorriso")
    bracos = recipe.get("bracos", "neutro")
    flor_id = recipe.get("flor", "mandacaru_original")
    movimento = recipe.get("movimento", "respirar")
    acessorio = recipe.get("acessorio", "nenhum")

    m = build_motion_tracks(movimento, op)
    legs_l, legs_r = mp.shapes_legs(recipe.get("pernas", m["leg_style"]))
    arm_l_sh, arm_r_sh = mp.shapes_arms(bracos)
    flower_shapes = flower_catalog.get(flor_id, flower_catalog["mandacaru_original"])

    # Piscadinha automatica suave se olhos forem "normal"
    eye_scale = [100, 100]
    if olhos in ("normal", "surpreso", "triste"):
        tb = int(op * 0.62)
        eye_scale = mp.kf_vec([
            (0, [100, 100]), (tb, [100, 100]),
            (tb + 3, [105, 8]), (tb + 6, [100, 100]), (op, [100, 100]),
        ])

    # Hierarquia de camadas (ordem Lottie: indice 0 = TOPO, ultimo indice = FUNDO)
    # Controladores Null:
    #   ind=100: root_ctrl (pivo nos pes 256, 456)
    #   ind=101: cactus_ctrl (pivo na base do cacto 254, 250, filho de root_ctrl)
    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(256, 456), pos=m["root_pos"], rot=m["root_rot"], scale=m["root_scale"])
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=m["cactus_rot"], parent=100)

    acc_layers = mp.build_accessory_layers(acessorio, op, next_ind=20)

    layers = []
    # Acessorios no topo
    layers.extend(acc_layers)
    # Flor modular (SEMPRE nomeada "flor" e ancorada em (300, 121)!)
    layers.append(mp.make_layer(10, "flor", op, flower_shapes, anchor=mp.DAISY_ANCHOR, rot=m["flower_rot"], parent=101, already_lottie_order=True))
    # Rosto (SEMPRE no vaso, filho do root_ctrl)
    layers.append(mp.make_layer(9, "olhos", op, mp.shapes_eyes(olhos), anchor=(254, 328), scale=eye_scale, parent=100))
    layers.append(mp.make_layer(8, "boca", op, mp.shapes_mouth(boca), anchor=(254, 348), parent=100))
    # Borda do vaso na frente da base do cacto
    layers.append(mp.make_layer(7, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100))
    # Cacto completo com espinhos
    layers.append(mp.make_layer(6, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101))
    # Corpo do vaso e terra
    layers.append(mp.make_layer(5, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100))
    # Bracos (ombros 178,326 e 328,326)
    layers.append(mp.make_layer(4, "braco_esq", op, arm_l_sh, anchor=(178, 326), rot=m["arm_l_rot"], parent=100))
    layers.append(mp.make_layer(3, "braco_dir", op, arm_r_sh, anchor=(328, 326), rot=m["arm_r_rot"], parent=100))
    # Pernas
    layers.append(mp.make_layer(2, "perna_esq", op, legs_l, anchor=(233, 395), parent=100))
    layers.append(mp.make_layer(1, "perna_dir", op, legs_r, anchor=(279, 395), parent=100))
    # Sombra no chao (12% opacidade, fundo 100% transparente!)
    layers.append(mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464), scale=m["shadow_scale"]))
    # Controladores Null
    layers.append(cactus_ctrl)
    layers.append(root_ctrl)

    return mp.build_lottie_doc(nome, op, layers)


def write_preview_html(built_items, skins_full):
    """Gera preview_fabrica.html leve para conferencia instantanea no navegador (zero tokens!)."""
    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fabrica do Mandu — Previa do Lote</title>
<style>
  body{{font-family:"Segoe UI",sans-serif;background:#F4F8F7;color:#142220;margin:0;padding:24px;}}
  .wrap{{max-width:1120px;margin:0 auto;}}
  header{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px;}}
  h1{{margin:0;font-size:22px;}} .sub{{color:#546966;font-size:13.5px;margin-top:4px;}}
  .bar{{background:#fff;border:1.5px solid #DCE5E3;border-radius:16px;padding:12px 16px;margin-bottom:20px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;}}
  button{{border:1.5px solid #DCE5E3;background:#fff;padding:7px 12px;border-radius:99px;font-weight:700;font-size:12.5px;cursor:pointer;}}
  button.active{{background:#0E5C53;color:#fff;border-color:#0E5C53;}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px;}}
  .card{{background:#fff;border:1.5px solid #DCE5E3;border-radius:18px;padding:14px;display:flex;flex-direction:column;align-items:center;}}
  .stage{{width:210px;height:210px;border-radius:14px;background:#fff;border:1px solid #E5ECEA;}}
  .stage.dark{{background:#141E1D;}}
  .title{{font-weight:800;font-size:15px;margin-top:10px;}}
  .meta{{font-size:12px;color:#546966;margin-top:4px;text-align:center;}}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
</head><body><div class="wrap">
<header>
  <div><h1>🏭 Fabrica do Mandu — Previa do Lote</h1>
  <div class="sub">Gerado 100% no seu PC (zero tokens) · Fundo transparente · Flor modular ativa</div></div>
  <button onclick="toggleBg()">🌙 Alternar Fundo Claro/Escuro</button>
</header>
<div class="bar"><strong>🌼 Testar Flor em Todas:</strong> <span id="pills"></span></div>
<div class="grid" id="grid"></div>
</div>
<script>
const ITEMS = {json.dumps(built_items, separators=(",", ":"))};
const SKINS = {json.dumps(skins_full, separators=(",", ":"))};
let skinId = "mandacaru_original";
let darkStage = false;
let anims = [];

function swapFlor(data, sid) {{
  const c = JSON.parse(JSON.stringify(data));
  const sk = SKINS.find(s => s.id === sid) || SKINS[0];
  const fl = c.layers.find(l => l.nm === "flor");
  if (fl) fl.shapes = JSON.parse(JSON.stringify(sk.shapes));
  return c;
}}
function renderPills() {{
  const el = document.getElementById("pills");
  el.innerHTML = "";
  SKINS.forEach(s => {{
    const b = document.createElement("button");
    b.textContent = s.emoji + " " + s.name;
    b.className = s.id === skinId ? "active" : "";
    b.onclick = () => {{ skinId = s.id; renderPills(); renderGrid(); }};
    el.appendChild(b);
  }});
}}
function renderGrid() {{
  anims.forEach(a => a.destroy()); anims = [];
  const g = document.getElementById("grid"); g.innerHTML = "";
  ITEMS.forEach(it => {{
    const card = document.createElement("div"); card.className = "card";
    card.innerHTML = `<div class="stage ${{darkStage ? 'dark' : ''}}"></div>
      <div class="title">${{it.titulo}}</div>
      <div class="meta">${{it.arquivo}} · ${{it.kb}} KB<br>${{it.resumo}}</div>`;
    g.appendChild(card);
    anims.push(lottie.loadAnimation({{
      container: card.querySelector(".stage"), renderer: "svg", loop: true, autoplay: true,
      animationData: swapFlor(it.data, skinId)
    }}));
  }});
}}
function toggleBg() {{ darkStage = !darkStage; document.querySelectorAll(".stage").forEach(s => s.classList.toggle("dark", darkStage)); }}
renderPills(); renderGrid();
</script></body></html>"""
    with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
        f.write(html)


def main():
    ap = argparse.ArgumentParser(description="Fabrica do Mandu: gera Lotties limpos a partir de receitas.json")
    ap.add_argument("--force", action="store_true", help="Regera todas as receitas mesmo sem mudancas")
    args = ap.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(RECIPES_PATH, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    catalog_path = os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flower_map = {s["id"]: s["shapes"] for s in skins_full}

    cache = {}
    if os.path.exists(CACHE_PATH) and not args.force:
        with open(CACHE_PATH, "r", encoding="utf-8") as f:
            cache = json.load(f)

    built_items = []
    created, updated, skipped = 0, 0, 0

    for rec in cfg["receitas"]:
        nome = rec["nome"]
        fname = f"{nome}.json"
        out_path = os.path.join(OUT_DIR, fname)
        rec_hash = hashlib.md5(json.dumps(rec, sort_keys=True).encode("utf-8")).hexdigest()

        if (not args.force) and os.path.exists(out_path) and cache.get(nome) == rec_hash:
            status = "SKIP"
            skipped += 1
            with open(out_path, "r", encoding="utf-8") as f:
                doc = json.load(f)
        else:
            status = "UPDATE" if os.path.exists(out_path) else "CREATE"
            if status == "CREATE": created += 1
            else: updated += 1
            doc = compile_recipe(rec, flower_map)
            assert doc["assets"] == []
            assert any(l.get("nm") == "flor" for l in doc["layers"])
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
            cache[nome] = rec_hash

        kb = round(os.path.getsize(out_path) / 1024.0, 1)
        print(f"  [{status:6s}] lottie/fabrica/{fname:28s} {kb:5.1f} KB")
        built_items.append({
            "titulo": rec.get("titulo", nome),
            "arquivo": fname,
            "kb": kb,
            "resumo": f"{rec.get('olhos','normal')} + {rec.get('boca','sorriso')} + {rec.get('movimento','respirar')} + {rec.get('acessorio','nenhum')}",
            "data": doc,
        })

    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2)

    write_preview_html(built_items, skins_full)
    print(f"\nResumo: {created} criadas, {updated} atualizadas, {skipped} puladas (ja em dia).")
    print(f"Previa pronta: {PREVIEW_HTML}")


if __name__ == "__main__":
    main()
