"""
Estudio Mandu — Animacao #2: Dia de Pular na Poca! (kaktu_chuva_poca.json)
Qualidade de estudio com fisica parabolica real e fluidez organica:
  - UNICO elemento externo: poca d'agua azulzinha minimalista no chao
  - Mandu (cacto 100% reto e firme!) com os bracinhos erguidos pro alto feito criancinha feliz
  - 4 pulinhos alegres desenhando um circulo em perspectiva dentro da poca (loop infinito perfeito!)
  - A cada toque do pezinho: ondinha concentrica + 4 gotinhas levissimas em arco parabolico real!
  - Fundo 100% transparente, 512x512 @ 30fps, 4.0s (120f), camada 'flor' 100% modular, zero cortes!
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

OUT_JSON = os.path.join(REPO_ROOT, "lottie", "luminosidade", "kaktu_chuva_poca.json")
PREVIEW_HTML = os.path.join(SCRIPT_DIR, "preview_chuva_poca.html")


def sample_1d(fn, op, step=2):
    ts = list(range(0, op, step)) + [op]
    out = []
    for idx, t in enumerate(ts):
        val = round(float(fn(t / float(op))), 3)
        if idx == len(ts) - 1:
            out.append({"t": t, "s": [val]})
        else:
            out.append({"t": t, "s": [val], "o": {"x": [0.333], "y": [0.333]}, "i": {"x": [0.667], "y": [0.667]}})
    return {"a": 1, "k": out}


def sample_vec(fn, op, step=2, is_pos=False):
    ts = list(range(0, op, step)) + [op]
    out = []
    for idx, t in enumerate(ts):
        vx, vy = fn(t / float(op))
        val3 = [round(float(vx), 2), round(float(vy), 2), 0 if is_pos else 100]
        if idx == len(ts) - 1:
            out.append({"t": t, "s": val3})
        else:
            entry = {
                "t": t, "s": val3,
                "o": {"x": 0.333 if is_pos else [0.333, 0.333, 0.333], "y": 0.333 if is_pos else [0.333, 0.333, 0.333]},
                "i": {"x": 0.667 if is_pos else [0.667, 0.667, 0.667], "y": 0.667 if is_pos else [0.667, 0.667, 0.667]},
            }
            if is_pos:
                entry["to"] = [0, 0, 0]; entry["ti"] = [0, 0, 0]
            out.append(entry)
    return {"a": 1, "k": out}


def hop_kinematics(u):
    """
    4 pulinhos completos em circulo dentro da poca (cada pulo = 0.25 do loop = 30 frames = 1.0s):
      P0 (frente)   -> (256, 463), scale 90
      P1 (esquerda) -> (214, 454), scale 86
      P2 (fundo)    -> (256, 445), scale 82
      P3 (direita)  -> (298, 454), scale 86
      P4 (=P0)      -> (256, 463), scale 90
    Retorna (x, y, base_scale, air_amount, squash, hop_idx, local_p).
    """
    pts = [
        (256.0, 463.0, 90.0),
        (214.0, 454.0, 86.0),
        (256.0, 445.0, 82.0),
        (298.0, 454.0, 86.0),
        (256.0, 463.0, 90.0),
    ]
    u_mod = u % 1.0
    seg = min(3, int(u_mod * 4.0))
    p = (u_mod * 4.0) - seg  # [0, 1) dentro do pulo atual

    x0, y0, s0 = pts[seg]
    x1, y1, s1 = pts[seg + 1]

    # Fase no chao (squash & impulso): p in [0, 0.22]; Fase no ar (parabola pura): p in [0.22, 0.92]; Pouso: [0.92, 1.0]
    t_takeoff, t_land = 0.20, 0.90
    if p < t_takeoff:
        # Squash gostoso no chao (pico em p=0.10)
        q = p / t_takeoff
        squash = math.sin(math.pi * q)
        return (x0, y0 + 2.5 * squash, s0, 0.0, squash, seg, p)
    elif p <= t_land:
        # Voo parabolico real (altura max 40px, translacao suave do ponto A pro ponto B)
        f = (p - t_takeoff) / (t_land - t_takeoff)  # [0, 1] no ar
        # Smooth ease horizontal
        fe = f * f * (3.0 - 2.0 * f)
        x = x0 + (x1 - x0) * fe
        y_ground = y0 + (y1 - y0) * fe
        s = s0 + (s1 - s0) * fe
        arc = 4.0 * f * (1.0 - f)  # parabola perfeita 0 -> 1 -> 0!
        # Stretch leve no impulso e na chegada
        stretch = -0.55 * math.sin(math.pi * f)
        return (x, y_ground - 40.0 * arc, s, arc, stretch, seg, p)
    else:
        # Inicio do impacto do pouso em (x1, y1) conectando perfeitamente com p=0 do proximo pulo!
        q = (p - t_land) / (1.0 - t_land)
        squash = 0.55 * math.sin(0.5 * math.pi * q)
        return (x1, y1 + 1.5 * squash, s1, 0.0, squash, seg, p)


def build_chuva_poca_studio():
    op = 120  # 4.0s @ 30fps — 4 pulinhos felizes em circulo dentro da poca!
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flor_orig = skins_full[0]["shapes"]

    leg_l_sh, leg_r_sh = mp.shapes_legs("neutro")
    arm_l_sh, arm_r_sh = mp.shapes_arms("comemorando")

    # Rostinho 100% feliz de criancinha na chuva (olhinhos ^ ^ + risada aberta + bochechinhas rosadas!)
    blush_l = mp.ellipse_path(208, 344, 9.5, 5.2)
    blush_r = mp.ellipse_path(300, 344, 9.5, 5.2)
    eyes_sh = [mp.shape_fill(blush_l, mp.C_CORAL, 34, nm="bl"), mp.shape_fill(blush_r, mp.C_CORAL, 34, nm="br")] + mp.shapes_eyes("feliz")
    mouth_sh = mp.shapes_mouth("risada")

    # 1. Corpo (root_ctrl): pula em circulo com squash & stretch natural e balancinho alegre!
    root_pos = sample_vec(lambda u: hop_kinematics(u)[:2], op, step=2, is_pos=True)

    def root_scale_fn(u):
        _, _, base_s, _, sq, _, _ = hop_kinematics(u)
        # sq > 0 => squash no chao (alarga e achata); sq < 0 => stretch no ar (alonga vertical)
        sx = base_s * (1.0 + 0.085 * sq)
        sy = base_s * (1.0 - 0.095 * sq)
        return (sx, sy)

    def root_rot_fn(u):
        _, _, _, air, _, seg, p = hop_kinematics(u)
        # Inclina alegremente na direcao do salto circular!
        dir_sign = [-1.0, 0.6, 1.0, -0.6][seg]
        return dir_sign * 7.5 * air

    root_ctrl = mp.make_null(
        100, "root_ctrl", op, anchor=(256, 456),
        pos=root_pos,
        scale=sample_vec(root_scale_fn, op, step=2, is_pos=False),
        rot=sample_1d(root_rot_fn, op, step=2),
    )

    # Cacto 100% reto e firme dentro do vaso (sem entortar!)
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=0, parent=100)

    # 2. Flor Mandacaru acompanha os pulinhos com atraso secundario gostoso (+3 frames)!
    def flor_rot_fn(u):
        _, _, _, air, sq, seg, _ = hop_kinematics(u - 0.035)
        sign = 1.0 if seg % 2 == 0 else -1.0
        return sign * (8.5 * air - 5.0 * sq)

    flor_scale = sample_vec(lambda u: (
        100.0 + 4.0 * hop_kinematics(u - 0.03)[4],
        100.0 - 4.0 * hop_kinematics(u - 0.03)[4],
    ), op, step=2, is_pos=False)

    # 3. Bracinhos erguidos pro alto vibrando de alegria em cada salto!
    arm_l_rot = sample_1d(lambda u: -12.0 * hop_kinematics(u)[3] + 9.0 * hop_kinematics(u)[4], op, step=2)
    arm_r_rot = sample_1d(lambda u: 12.0 * hop_kinematics(u)[3] - 9.0 * hop_kinematics(u)[4], op, step=2)

    # 4. Perninhas chutam abertas alegres no ar e voltam retas ao pisar na poca!
    leg_l_rot = sample_1d(lambda u: 24.0 * hop_kinematics(u)[3], op, step=2)
    leg_r_rot = sample_1d(lambda u: -24.0 * hop_kinematics(u)[3], op, step=2)

    # 5. UNICO ELEMENTO EXTERNO: Poca d'agua azulzinha minimalista + reflexos suaves!
    puddle_sh = [
        mp.shape_fill(mp.ellipse_path(256, 458, 146, 28), "#7AD4FA", 92, nm="poca"),
        mp.shape_stroke(mp.ellipse_path(256, 458, 146, 28), "#3BA8DD", 3.2, 85, nm="pocas"),
        mp.shape_fill(mp.ellipse_path(216, 452, 46, 6.5), "#D4F4FF", 70, nm="br1"),
        mp.shape_fill(mp.ellipse_path(306, 465, 28, 4.5), "#D4F4FF", 55, nm="br2"),
    ]
    # A poca da uma leve ondulada elastica quando o pezinho bate!
    puddle_sc = sample_vec(lambda u: (
        100.0 + 3.2 * max(0.0, hop_kinematics(u)[4]),
        100.0 + 4.5 * max(0.0, hop_kinematics(u)[4]),
    ), op, step=2, is_pos=False)

    # 6. Ondinha concentrica + 4 gotinhas levissimas de splash nascendo exatamente onde o pezinho pousa!
    #    Impactos em t = 0 (256,463), t = 28 (214,454), t = 58 (256,445), t = 88 (298,454)
    impacts = [
        (0, 256.0, 463.0),
        (28, 214.0, 454.0),
        (58, 256.0, 445.0),
        (88, 298.0, 454.0),
    ]

    def make_ripple_layer(ind, t_hit, ix, iy):
        dur = 20
        ring_sh = [mp.shape_stroke(mp.ellipse_path(ix, iy, 68, 13), "#FFFFFF", 2.8, nm="r")]
        def sc_fn(u):
            t = (u * op - t_hit) % op
            if t < dur:
                f = t / float(dur)
                s = 42.0 + 78.0 * (1.0 - (1.0 - f) ** 2)
                return (s, s)
            return (42.0, 42.0)
        def op_fn(u):
            t = (u * op - t_hit) % op
            if t < dur:
                f = t / float(dur)
                return 80.0 * (1.0 - f)
            return 0.0
        return mp.make_layer(ind, f"onda_{ind}", op, ring_sh, anchor=(ix, iy),
                             scale=sample_vec(sc_fn, op, step=2, is_pos=False),
                             opacity=sample_1d(op_fn, op, step=2))

    ripple_layers = [make_ripple_layer(30 + k, th, ix, iy) for k, (th, ix, iy) in enumerate(impacts)]

    # 4 gotinhas parabolicas levissimas disparadas a cada batida do pezinho (2 pra esq, 2 pra dir)
    splash_layers = []
    drop_specs = [
        (-28.0, -28.0, 4.2, -32.0),  # esquerda mais alta
        (-16.0, -18.0, 3.3, -24.0),  # esquerda baixinha
        ( 28.0, -28.0, 4.2,  32.0),  # direita mais alta
        ( 16.0, -18.0, 3.3,  24.0),  # direita baixinha
    ]
    for d_idx, (vx, peak_y, rad, x_off) in enumerate(drop_specs):
        dur = 16
        # Posicao relativa baseada no impacto mais recente (com parabola real de gravidade!)
        def active_drop(u, _vx=vx, _py=peak_y, _xo=x_off):
            best_t = 999.0
            best_xy = (256.0, 460.0)
            for th, ix, iy in impacts:
                dt = (u * op - th) % op
                if dt < best_t:
                    best_t = dt
                    best_xy = (ix, iy)
            ix, iy = best_xy
            if best_t < dur:
                f = best_t / float(dur)
                arc = 4.0 * f * (1.0 - f)
                return (ix + _xo + _vx * f, iy - 4.0 + _py * arc, 92.0 * (1.0 - f * f))
            return (ix + _xo, iy, 0.0)

        d_sh = [mp.shape_fill(mp.ellipse_path(0, 0, rad, rad * 1.15), "#56C3F5", nm=f"dr{d_idx}")]
        p_fn = lambda u, _ad=active_drop: _ad(u)[:2]
        o_fn = lambda u, _ad=active_drop: _ad(u)[2]
        splash_layers.append(mp.make_layer(
            40 + d_idx, f"splash_{d_idx}", op, d_sh, anchor=(0, 0),
            pos=sample_vec(p_fn, op, step=2, is_pos=True),
            opacity=sample_1d(o_fn, op, step=2),
        ))

    # Sombra bem sutil sob o Mandu dentro da poca acompanhando o pulo circular
    shadow_pos = sample_vec(lambda u: (hop_kinematics(u)[0], hop_kinematics(u)[1] + 2.0), op, step=2, is_pos=True)
    shadow_sc = sample_vec(lambda u: (
        (hop_kinematics(u)[2] / 90.0) * (76.0 - 24.0 * hop_kinematics(u)[3]),
        (hop_kinematics(u)[2] / 90.0) * (76.0 - 24.0 * hop_kinematics(u)[3]),
    ), op, step=2, is_pos=False)
    sh_shadow = [mp.shape_fill(mp.ellipse_path(0, 0, 74, 11), mp.C_INK, opacity=10, nm="sombra")]

    layers = splash_layers + [
        mp.make_layer(10, "flor", op, flor_orig, anchor=mp.DAISY_ANCHOR, rot=sample_1d(flor_rot_fn, op, step=2), scale=flor_scale, parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos", op, eyes_sh, anchor=(254, 328), parent=100),
        mp.make_layer(8, "boca", op, mouth_sh, anchor=(254, 348), parent=100),
        mp.make_layer(7, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(6, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(5, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(4, "braco_esq", op, arm_l_sh, anchor=(178, 326), rot=arm_l_rot, parent=100),
        mp.make_layer(3, "braco_dir", op, arm_r_sh, anchor=(328, 326), rot=arm_r_rot, parent=100),
        mp.make_layer(2, "perna_esq", op, leg_l_sh, anchor=(233, 395), rot=leg_l_rot, parent=100),
        mp.make_layer(1, "perna_dir", op, leg_r_sh, anchor=(279, 395), rot=leg_r_rot, parent=100),
        mp.make_layer(97, "sombra_chao", op, sh_shadow, anchor=(0, 0), pos=shadow_pos, scale=shadow_sc),
    ] + ripple_layers + [
        mp.make_layer(99, "poca_agua", op, puddle_sh, anchor=(256, 458), scale=puddle_sc),
        cactus_ctrl,
        root_ctrl,
    ]

    doc = mp.build_lottie_doc("kaktu_chuva_poca", op, layers)
    assert doc["assets"] == []
    assert any(l.get("nm") == "flor" for l in doc["layers"])
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    kb = round(os.path.getsize(OUT_JSON) / 1024.0, 1)
    print(f"  [OK] lottie/luminosidade/kaktu_chuva_poca.json ({kb} KB)")
    return doc, skins_full, kb


def build_preview(doc, skins_full, kb):
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Estúdio Mandú — Dia de Pular na Poça</title>
<style>
  *{{box-sizing:border-box;}}
  body{{font-family:"Segoe UI",sans-serif;background:#F4F8F7;color:#142220;margin:0;padding:28px 20px;}}
  .wrap{{max-width:860px;margin:0 auto;}}
  .card{{background:#fff;border:1.5px solid #DCE5E3;border-radius:24px;padding:24px;display:grid;grid-template-columns:340px 1fr;gap:26px;align-items:center;box-shadow:0 12px 30px rgba(14,92,83,.06);}}
  @media(max-width:740px){{.card{{grid-template-columns:1fr;text-align:center;}}}}
  .stage{{width:320px;height:320px;margin:0 auto;border-radius:20px;border:1.5px solid #DCE5E3;background:#fff;display:flex;align-items:center;justify-content:center;}}
  .stage.dark{{background:#141E1D;border-color:#2B3D3B;}}
  .stage.check{{background-color:#F2F5F4;background-image:linear-gradient(45deg,#DDE4E2 25%,transparent 25%),linear-gradient(-45deg,#DDE4E2 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#DDE4E2 75%),linear-gradient(-45deg,transparent 75%,#DDE4E2 75%);background-size:18px 18px;background-position:0 0,0 9px,9px -9px,-9px 0;}}
  #anim{{width:96%;height:96%;}}
  h1{{margin:0 0 8px;font-size:24px;font-weight:800;}}
  p{{color:#546966;font-size:14px;line-height:1.55;margin:0 0 14px;}}
  .row{{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;}}
  button{{border:1.5px solid #DCE5E3;background:#fff;padding:7px 12px;border-radius:99px;font-weight:700;font-size:12.5px;cursor:pointer;}}
  button.active, button.primary{{background:#0E5C53;color:#fff;border-color:#0E5C53;}}
  .chip{{font-size:12px;font-weight:700;background:#EBF3F1;color:#0E5C53;padding:4px 10px;border-radius:8px;}}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
</head><body><div class="wrap">
<div class="card">
  <div class="stage" id="st"><div id="anim"></div></div>
  <div>
    <h1>💧 Dia de Pular na Poça!</h1>
    <p><strong>1 único elemento externo (poça azulzinha):</strong> Mandú com os bracinhos pro alto feito criancinha feliz dá 4 pulinhos em círculo com física parabólica real, ondinha concêntrica e gotinhas levíssimas de splash a cada toque do pezinho.</p>
    <div class="row">
      <span class="chip">kaktu_chuva_poca.json</span>
      <span class="chip">{kb} KB</span>
      <span class="chip">Loop 4,0s · 30 fps</span>
      <span class="chip">Fundo Transparente</span>
    </div>
    <div class="row">
      <button id="bgBtn" onclick="cycleBg()">🎨 Fundo: Branco</button>
      <button id="spBtn" onclick="cycleSp()">⚡ 1x</button>
      <button class="primary" onclick="dl()">⬇ Baixar .json</button>
    </div>
    <div style="margin-top:14px;font-size:12.5px;font-weight:700;">🌼 Testar Flor Modular:</div>
    <div class="row" id="pills"></div>
  </div>
</div>
</div>
<script>
const RAW = {json.dumps(doc, separators=(",", ":"))};
const SKINS = {json.dumps(skins_full, separators=(",", ":"))};
let anim = null, sid = "mandacaru_original", bg = 0, spI = 1;
const bgs = ["", "check", "dark"], bgL = ["🎨 Fundo: Branco", "🏁 Fundo: Transparente", "🌙 Fundo: Escuro"], sps = [0.5, 1.0, 1.5];

function makeData() {{
  const c = JSON.parse(JSON.stringify(RAW));
  const sk = SKINS.find(s => s.id === sid) || SKINS[0];
  const fl = c.layers.find(l => l.nm === "flor");
  if (fl) fl.shapes = JSON.parse(JSON.stringify(sk.shapes));
  return c;
}}
function load() {{
  if (anim) anim.destroy();
  anim = lottie.loadAnimation({{ container: document.getElementById("anim"), renderer: "svg", loop: true, autoplay: true, animationData: makeData() }});
  anim.setSpeed(sps[spI]);
}}
function renderPills() {{
  const b = document.getElementById("pills"); b.innerHTML = "";
  SKINS.forEach(s => {{
    const btn = document.createElement("button");
    btn.textContent = s.emoji + " " + s.name;
    btn.className = s.id === sid ? "active" : "";
    btn.onclick = () => {{ sid = s.id; renderPills(); load(); }};
    b.appendChild(btn);
  }});
}}
function cycleBg() {{ bg = (bg + 1) % 3; document.getElementById("bgBtn").textContent = bgL[bg]; document.getElementById("st").className = "stage " + bgs[bg]; }}
function cycleSp() {{ spI = (spI + 1) % 3; if (anim) anim.setSpeed(sps[spI]); document.getElementById("spBtn").textContent = "⚡ " + sps[spI] + "x"; }}
function dl() {{
  const blob = new Blob([JSON.stringify(makeData())], {{type:"application/json"}});
  const u = URL.createObjectURL(blob); const a = document.createElement("a");
  a.href = u; a.download = "kaktu_chuva_poca.json"; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
}}
renderPills(); load();
</script></body></html>"""
    with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_chuva_poca.html")


if __name__ == "__main__":
    print("=== ESTUDIO MANDU — GERANDO DIA DE PULAR NA POCA ===")
    doc, skins, kb = build_chuva_poca_studio()
    build_preview(doc, skins, kb)
    print("Pronto! Abra fabrica/preview_chuva_poca.html no navegador.")
