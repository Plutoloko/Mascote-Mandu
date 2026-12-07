"""
Estudio Mandu — Animacao #1: Vento Forte com Giro (kaktu_vento_forte.json)
Atuacao pura estilo desenho animado / Chaplin — ZERO linhas de vento desenhadas!
Coreografia em loop infinito (4.0s = 120f @ 30fps):
  - 0..34f   : Mandu inclina firme contra a rajada, flor balanca forte feito palmeira
  - 34..86f  : A rajada pega ele de jeito! Ele sobe levemente do chao e GIRA 2 voltas fluidas
               (ilusao 3D limpa: rosto some quando esta de costas mostrando o verso do vaso,
               bracinhos abrem no ar, flor acompanha o redemoinho!)
  - 86..120f : Aterrissa com squash & stretch fofo, da uma balancadinha recuperando o equilibrio
               e volta suavemente a se firmar contra o vento (loop infinito perfeito!).
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

OUT_JSON = os.path.join(REPO_ROOT, "lottie", "luminosidade", "kaktu_vento_forte.json")
PREVIEW_HTML = os.path.join(SCRIPT_DIR, "preview_vento_forte.html")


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


def smoothstep(edge0, edge1, x):
    t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def spin_envelope(u):
    """0 fora do giro, sobe macio em u=0.28..0.38, fica 1 no auge, desce macio em u=0.66..0.76."""
    return smoothstep(0.26, 0.36, u) * (1.0 - smoothstep(0.66, 0.76, u))


def spin_angle(u):
    """Angulo acumulado de 2 voltas completas (0 -> 4*pi) suaves com aceleracao e desaceleracao!"""
    s = smoothstep(0.27, 0.75, u)
    return 4.0 * math.pi * s  # 2 voltas completas (0 -> 720 deg), volta exato a cos=1!


def build_cactus_separated():
    c_body = mp.path_from_cubics((191, 251), [
        ((176, 194), (168, 138), (182, 98)), ((196, 62), (222, 50), (250, 50)),
        ((282, 50), (310, 68), (320, 108)), ((328, 148), (324, 202), (315, 251)),
        ((276, 256), (228, 256), (191, 251)),
    ], True)
    ribs = [
        mp.path_from_cubics((240, 52), [((202, 72), (190, 146), (204, 251))], False),
        mp.path_from_cubics((246, 51), [((224, 82), (218, 152), (226, 252))], False),
        mp.path_from_cubics((251, 51), [((250, 100), (249, 170), (250, 252))], False),
        mp.path_from_cubics((257, 51), [((276, 84), (280, 154), (275, 252))], False),
        mp.path_from_cubics((264, 52), [((298, 76), (306, 150), (298, 251))], False),
    ]
    sp_b = [
        mp.thorn_path(174, 114, 195, 9.5, 2.8), mp.thorn_path(188, 84, -145, 9.5, 2.8),
        mp.thorn_path(212, 62, -120, 9.5, 2.8), mp.thorn_path(248, 50, -90, 9.5, 2.8),
        mp.thorn_path(284, 56, -65, 9.5, 2.8),  mp.thorn_path(307, 72, -45, 9.5, 2.8),
        mp.thorn_path(320, 212, 10, 9.0, 2.7),
    ]
    sh_body = [mp.shape_fill(s, mp.C_INK, nm=f"sb{i}") for i, s in enumerate(sp_b)] + [
        mp.shape_fill(c_body, mp.C_TEAL, nm="cb"),
        *[mp.shape_stroke(r, mp.C_RIB, 3.2, nm=f"rb{i}") for i, r in enumerate(ribs)],
        mp.shape_stroke(c_body, mp.C_INK, 5.0, nm="cbs"),
    ]

    c_left = mp.path_from_cubics((194, 236), [
        ((150, 234), (120, 204), (118, 162)), ((116, 134), (138, 126), (152, 138)),
        ((164, 148), (165, 174), (184, 192)), ((188, 208), (192, 224), (194, 236)),
    ], True)
    sp_l = [
        mp.thorn_path(138, 214, 145, 9.0, 2.7), mp.thorn_path(120, 184, 168, 9.0, 2.7),
        mp.thorn_path(117, 155, 192, 9.0, 2.7), mp.thorn_path(138, 131, -95, 9.0, 2.7),
    ]
    sh_left = [mp.shape_fill(s, mp.C_INK, nm=f"sl{i}") for i, s in enumerate(sp_l)] + [
        mp.shape_fill(c_left, mp.C_TEAL, nm="cl"),
        mp.shape_stroke(mp.path_from_cubics((135, 135), [((126, 164), (138, 208), (188, 224))], False), mp.C_RIB, 3.2, nm="cl1"),
        mp.shape_stroke(mp.path_from_cubics((147, 138), [((142, 164), (156, 196), (188, 210))], False), mp.C_RIB, 3.2, nm="cl2"),
        mp.shape_stroke(c_left, mp.C_INK, 5.0, nm="cls"),
    ]

    c_right = mp.path_from_cubics((291, 148), [
        ((284, 174), (288, 194), (308, 197)), ((352, 202), (394, 170), (396, 114)),
        ((398, 78), (378, 66), (358, 74)), ((340, 82), (336, 104), (324, 122)),
        ((314, 136), (302, 142), (291, 148)),
    ], True)
    sp_r = [
        mp.thorn_path(368, 71, -85, 9.5, 2.8), mp.thorn_path(391, 88, -32, 9.5, 2.8),
        mp.thorn_path(396, 120, 4, 9.5, 2.8),  mp.thorn_path(384, 156, 30, 9.5, 2.8),
        mp.thorn_path(358, 184, 58, 9.5, 2.8),
    ]
    sh_right = [mp.shape_fill(s, mp.C_INK, nm=f"sr{i}") for i, s in enumerate(sp_r)] + [
        mp.shape_fill(c_right, mp.C_TEAL, nm="cr"),
        mp.shape_stroke(mp.path_from_cubics((366, 73), [((366, 116), (352, 158), (291, 166))], False), mp.C_RIB, 3.2, nm="cr1"),
        mp.shape_stroke(mp.path_from_cubics((380, 77), [((384, 126), (366, 174), (296, 182))], False), mp.C_RIB, 3.2, nm="cr2"),
        mp.shape_stroke(c_right, mp.C_INK, 5.0, nm="crs"),
    ]
    return sh_body, sh_left, sh_right


def build_vento_girando():
    op = 120  # 4.0s @ 30fps — loop infinito suave!
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flor_orig = skins_full[0]["shapes"]

    sh_body, sh_left, sh_right = build_cactus_separated()
    leg_l_sh, leg_r_sh = mp.shapes_legs("neutro")

    # Bracinhos abertos estilo "woooah!" que acompanham tanto o esforco quanto o giro!
    arm_l_sh = [
        mp.shape_stroke(mp.path_from_cubics((178, 326), [((148, 324), (132, 310), (126, 286))], False), mp.C_INK, 6.0, nm="al"),
        mp.shape_fill(mp.ellipse_path(124, 276, 9.5, 12.0, -18), mp.C_INK, nm="hlp"),
        mp.shape_fill(mp.ellipse_path(133, 278, 4.5, 7.5, 25), mp.C_INK, nm="hlt"),
    ]
    arm_r_sh = [
        mp.shape_stroke(mp.path_from_cubics((328, 326), [((358, 324), (374, 310), (380, 286))], False), mp.C_INK, 6.0, nm="ar"),
        mp.shape_fill(mp.ellipse_path(382, 276, 9.5, 12.0, 18), mp.C_INK, nm="hrp"),
        mp.shape_fill(mp.ellipse_path(373, 278, 4.5, 7.5, -25), mp.C_INK, nm="hrt"),
    ]

    # Rostinho 1: esforco fofo contra o vento (olhinhos curvos semicerrados + bochechinhas + boca determinada)
    el_sq = mp.path_from_cubics((214, 322), [((228, 324), (236, 327), (237, 329)), ((236, 331), (228, 334), (214, 336))], False)
    er_sq = mp.path_from_cubics((294, 322), [((280, 324), (272, 327), (271, 329)), ((272, 331), (280, 334), (294, 336))], False)
    blush_l = mp.ellipse_path(208, 344, 9.5, 5.2)
    blush_r = mp.ellipse_path(300, 344, 9.5, 5.2)
    face_brace_sh = [
        mp.shape_fill(blush_l, mp.C_CORAL, 32, nm="bl"), mp.shape_fill(blush_r, mp.C_CORAL, 32, nm="br"),
        mp.shape_stroke(el_sq, mp.C_INK, 4.8, nm="el"), mp.shape_stroke(er_sq, mp.C_INK, 4.8, nm="er"),
        mp.shape_stroke(mp.path_from_cubics((245, 348), [((250, 344), (258, 352), (263, 347))], False), mp.C_INK, 4.5, nm="mo"),
    ]

    # Rostinho 2: durante o giro ("woooah!" super fofo — olhinhos felizes/espremidos + boquinha 'o'!)
    face_spin_sh = [
        mp.shape_fill(blush_l, mp.C_CORAL, 40, nm="bl"), mp.shape_fill(blush_r, mp.C_CORAL, 40, nm="br"),
        mp.shape_stroke(el_sq, mp.C_INK, 4.8, nm="el"), mp.shape_stroke(er_sq, mp.C_INK, 4.8, nm="er"),
        mp.shape_fill(mp.ellipse_path(254, 351, 8.2, 9.5), mp.C_INK, nm="mo"),
    ]

    # === COREOGRAFIA FLUIDA: INCLINA -> LEVANTA GIRANDO 2 VOLTAS -> ATERRISSA FOFO ===
    # 1. Posicao do corpo: centro seguro (258, 458), levanta macio -34px girando em mini espiral + aterrissa!
    def pos_fn(u):
        env = spin_envelope(u)
        ang = spin_angle(u)
        # Antes/depois do giro: leve balanco contra o vento; no giro: flutua em mini espiral!
        lift = 36.0 * env + 4.0 * math.sin(2.0 * math.pi * u) * (1.0 - env)
        sway_x = 12.0 * math.sin(ang) * env + 6.0 * math.sin(2.0 * math.pi * u - 0.5) * (1.0 - env)
        # Mini impacto suave na aterrissagem (u ~ 0.76..0.82)
        land = math.exp(-((u - 0.77) / 0.045) ** 2)
        return (258.0 + sway_x, 458.0 - lift + 5.0 * land)

    # 2. Escala (com ILUSAO 3D DE GIRO no scaleX: cos(spin_angle)!) + squash na antecipacao e aterrissagem!
    def scale_fn(u):
        env = spin_envelope(u)
        c = math.cos(spin_angle(u))
        # Evita ficar exatamente 0.000 para nao piscar stroke fino demais
        sx_sign = 1.0 if c >= 0 else -1.0
        sx_mag = max(0.08, abs(c))
        # Antecipacao antes de levantar (u ~ 0.25) e squash na aterrissagem (u ~ 0.77)
        antic = math.exp(-((u - 0.24) / 0.045) ** 2)
        land = math.exp(-((u - 0.77) / 0.05) ** 2)
        stretch = 0.06 * env - 0.09 * antic - 0.10 * land
        base = 88.0
        sy = base * (1.0 + stretch)
        sx = base * (1.0 - stretch * 0.7) * sx_sign * sx_mag
        return (sx, sy)

    # 3. Inclinacao do corpo: inclina contra o vento (-11 deg) e oscila como um piaozinho no giro!
    def rot_fn(u):
        env = spin_envelope(u)
        ang = spin_angle(u)
        brace_tilt = -10.0 - 4.5 * math.sin(2.0 * math.pi * u)
        spin_tilt = 9.0 * math.sin(ang * 0.5)
        # Balancadinha fofa pos-aterrissagem recuperando o equilibrio (u ~ 0.78..0.96)
        wobble = 6.5 * math.sin(24.0 * math.pi * (u - 0.77)) * math.exp(-((u - 0.84) / 0.09) ** 2)
        return brace_tilt * (1.0 - env) + spin_tilt * env + wobble

    root_ctrl = mp.make_null(
        100, "root_ctrl", op, anchor=(256, 456),
        pos=sample_vec(pos_fn, op, step=2, is_pos=True),
        scale=sample_vec(scale_fn, op, step=2, is_pos=False),
        rot=sample_1d(rot_fn, op, step=2),
    )

    # 4. Visibilidade REAL frente/costas do rosto (some quando cos(spin_angle) < 0, mostrando costas lisas do vaso!)
    face_brace_opa = sample_1d(lambda u: 100.0 if (math.cos(spin_angle(u)) > 0.05 and spin_envelope(u) < 0.35) else 0.0, op, step=1)
    face_spin_opa = sample_1d(lambda u: 100.0 if (math.cos(spin_angle(u)) > 0.05 and spin_envelope(u) >= 0.35) else 0.0, op, step=1)

    # 5. Cacto 100% reto e firme dentro do vaso (sem entortar — so a flor balanca feito palmeira!)
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=0, parent=100)
    c_left_rot = 0
    c_right_rot = 0

    # 6. FLOR ESTILO PALMEIRA NO VENDAVAL (balanca e tremula forte tanto antes quanto durante o giro!)
    stem_rot = sample_1d(lambda u: (
        16.0 + 14.0 * spin_envelope(u) + 7.5 * math.sin(14.0 * math.pi * u) + 3.5 * math.sin(22.0 * math.pi * u + 0.8)
    ), op, step=2)
    flor_stem_ctrl = mp.make_null(102, "flor_stem_ctrl", op, anchor=(292, 134), rot=stem_rot, parent=101)

    flor_scale = sample_vec(lambda u: (
        108.0 + 9.0 * spin_envelope(u) + 4.0 * math.sin(16.0 * math.pi * u),
        92.0 - 7.0 * spin_envelope(u) - 3.5 * math.sin(16.0 * math.pi * u),
    ), op, step=2, is_pos=False)

    # 7. Bracos: abaixados segurando firme no vento -> abrem no alto durante o giro!
    arm_l_rot = sample_1d(lambda u: -68.0 * (1.0 - spin_envelope(u)) + (-8.0 + 10.0 * math.sin(12.0 * math.pi * u)) * spin_envelope(u), op, step=2)
    arm_r_rot = sample_1d(lambda u: 68.0 * (1.0 - spin_envelope(u)) + (8.0 - 10.0 * math.sin(12.0 * math.pi * u)) * spin_envelope(u), op, step=2)

    # 8. Pernas: firmes no chao com mini passos -> chutam alegres no ar girando!
    leg_l_rot = sample_1d(lambda u: 12.0 * math.sin(8.0 * math.pi * u) * (1.0 - spin_envelope(u)) + (16.0 + 14.0 * math.sin(16.0 * math.pi * u)) * spin_envelope(u), op, step=2)
    leg_r_rot = sample_1d(lambda u: -12.0 * math.sin(8.0 * math.pi * u) * (1.0 - spin_envelope(u)) + (-16.0 - 14.0 * math.sin(16.0 * math.pi * u)) * spin_envelope(u), op, step=2)

    # 9. Sombra no chao acompanha o voo (diminui no ar e cresce na aterrissagem!)
    shadow_pos = sample_vec(lambda u: (
        258.0 + 10.0 * math.sin(spin_angle(u)) * spin_envelope(u) + 5.0 * math.sin(2.0 * math.pi * u - 0.5) * (1.0 - spin_envelope(u)),
        464.0,
    ), op, step=3, is_pos=True)
    shadow_sc = sample_vec(lambda u: (
        94.0 - 30.0 * spin_envelope(u),
        94.0 - 26.0 * spin_envelope(u),
    ), op, step=3, is_pos=False)

    layers = [
        mp.make_layer(10, "flor", op, flor_orig, anchor=mp.DAISY_ANCHOR, scale=flor_scale, parent=102, already_lottie_order=True),
        mp.make_layer(9, "rosto_giro", op, face_spin_sh, anchor=(254, 336), opacity=face_spin_opa, parent=100),
        mp.make_layer(8, "rosto_vento", op, face_brace_sh, anchor=(254, 336), opacity=face_brace_opa, parent=100),
        mp.make_layer(7, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(6, "cacto_braco_dir", op, sh_right, anchor=(296, 174), rot=c_right_rot, parent=101),
        mp.make_layer(5, "cacto_corpo", op, sh_body, anchor=(254, 250), parent=101),
        mp.make_layer(4, "cacto_braco_esq", op, sh_left, anchor=(190, 212), rot=c_left_rot, parent=101),
        mp.make_layer(3, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(12, "braco_esq", op, arm_l_sh, anchor=(178, 326), rot=arm_l_rot, parent=100),
        mp.make_layer(13, "braco_dir", op, arm_r_sh, anchor=(328, 326), rot=arm_r_rot, parent=100),
        mp.make_layer(2, "perna_esq", op, leg_l_sh, anchor=(233, 395), rot=leg_l_rot, parent=100),
        mp.make_layer(1, "perna_dir", op, leg_r_sh, anchor=(279, 395), rot=leg_r_rot, parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464), pos=shadow_pos, scale=shadow_sc),
        flor_stem_ctrl,
        cactus_ctrl,
        root_ctrl,
    ]

    doc = mp.build_lottie_doc("kaktu_vento_forte", op, layers)
    assert doc["assets"] == []
    assert any(l.get("nm") == "flor" for l in doc["layers"])
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    kb = round(os.path.getsize(OUT_JSON) / 1024.0, 1)
    print(f"  [OK] lottie/luminosidade/kaktu_vento_forte.json ({kb} KB)")
    return doc, skins_full, kb


def build_preview(doc, skins_full, kb):
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Estúdio Mandú — Vento Forte Girando</title>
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
    <h1>🌪️ Vento Forte — Girando no Redemoinho!</h1>
    <p><strong>Zero desenhos de vento:</strong> Mandú se firma contra a rajada, é pego pelo vento dando <strong>2 voltas fluidas no ar</strong> (mostrando as costas lisinhas do vaso ao girar!) e aterrissa fofo recuperando o equilíbrio com a flor balançando igual palmeira.</p>
    <div class="row">
      <span class="chip">kaktu_vento_forte.json</span>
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
  a.href = u; a.download = "kaktu_vento_forte.json"; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
}}
renderPills(); load();
</script></body></html>"""
    with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_vento_forte.html")


if __name__ == "__main__":
    print("=== ESTUDIO MANDU — GERANDO VENTO FORTE GIRANDO ===")
    doc, skins, kb = build_vento_girando()
    build_preview(doc, skins, kb)
    print("Pronto! Abra fabrica/preview_vento_forte.html no navegador.")
