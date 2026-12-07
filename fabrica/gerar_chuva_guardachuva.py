"""
Estudio Mandu — Animacao #5 (v3): Chuva com Guarda-Chuva do Meia-Sombra (kaktu_chuva_guardachuva.json)
Copia EXATAMENTE o mesmo guarda-chuva listrado Kaktu (terracota + creme + verde-petroleo) com cabo
de madeira, mao travada em (367, 292) e abertura elastica fluida do kaktu_meia_sombra.json,
substituindo o sol por:
  - Caminhada alegre com pezinhos levantando
  - Flor Mandacaru nascendo como aviso de chuva (camada modular 'flor')
  - Guarda-chuva abrindo exatamente igual ao Meia-Sombra (-28 deg)
  - Gotinhas fininhas e delicadas de chuva caindo sobre a copa enquanto Mandu sorri feliz (^ ^)
  - Loop infinito perfeito (5.0s = 150f @ 30fps), fundo 100% transparente, 512x512, zero cortes!
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

OUT_JSON = os.path.join(REPO_ROOT, "lottie", "luminosidade", "kaktu_chuva_guardachuva.json")
PREVIEW_HTML = os.path.join(SCRIPT_DIR, "preview_chuva_guardachuva.html")

# Paleta EXATA do guarda-chuva do kaktu_meia_sombra.json
C_UMB_1 = "#ED965D"      # Faixa terracota
C_UMB_2 = "#FFF5E4"      # Faixa creme suave
C_UMB_3 = "#529E96"      # Faixa verde-petroleo Kaktu
C_WOOD = "#8C583A"       # Cabo e gancho de madeira
C_CHEEK = "#F2846E"

MASCOT_SCALE = 80.0
MASCOT_GROUND_X = 274.0
MASCOT_GROUND_Y = 468.0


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


def smoothstep(e0, e1, x):
    if e1 <= e0:
        return 1.0 if x >= e1 else 0.0
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0)))
    return t * t * (3.0 - 2.0 * t)


def spring_pop(f, overshoot=0.14):
    if f <= 0.0: return 0.0
    if f >= 1.0: return 1.0
    if f < 0.62:
        return (1.0 + overshoot) * math.sin((f / 0.62) * math.pi * 0.5)
    q = (f - 0.62) / 0.38
    return (1.0 + overshoot) - overshoot * (q * q * (3.0 - 2.0 * q))


def build_chuva_meia_sombra_style():
    op = 150  # 5.0s @ 30fps — 5 passadas suaves + guarda-chuva identico ao Meia-Sombra + chuva!
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flor_orig = skins_full[0]["shapes"]

    # ==========================================================================
    # 1. GEOMETRIA EXATA DO GUARDA-CHUVA DO MEIA-SOMBRA!
    # ==========================================================================
    UX = 367.0
    APEX_Y = -84.0
    RIM_Y = -4.0

    arm_right_hold = mp.path_from_cubics((328, 326), [((350, 326), (362, 314), (366, 294))], False)
    hand_right_hold = mp.ellipse_path(367, 292, 10.5, 11.0, rot_deg=-15)
    arm_left_hip = mp.path_from_cubics((178, 326), [
        ((154, 338), (148, 356), (158, 369)),
        ((166, 378), (180, 378), (190, 375)),
    ], False)

    umb_pole = mp.path_from_cubics((UX, APEX_Y - 12.0), [((UX, 80.0), (UX, 210.0), (UX, 326.0))], False)
    umb_hook = mp.path_from_cubics((UX, 324.0), [((UX, 344.0), (UX + 22.0, 344.0), (UX + 22.0, 326.0))], False)

    umb_canopy_full = mp.path_from_cubics((UX - 134.0, RIM_Y), [
        ((UX - 122.0, RIM_Y - 60.0), (UX - 56.0, APEX_Y), (UX, APEX_Y)),
        ((UX + 56.0, APEX_Y), (UX + 122.0, RIM_Y - 60.0), (UX + 134.0, RIM_Y)),
        ((UX + 104.0, RIM_Y - 12.0), (UX + 72.0, RIM_Y - 12.0), (UX + 46.0, RIM_Y)),
        ((UX + 18.0, RIM_Y - 12.0), (UX - 18.0, RIM_Y - 12.0), (UX - 46.0, RIM_Y)),
        ((UX - 72.0, RIM_Y - 12.0), (UX - 104.0, RIM_Y - 12.0), (UX - 134.0, RIM_Y)),
    ], True)
    umb_center_panel = mp.path_from_cubics((UX - 46.0, RIM_Y), [
        ((UX - 42.0, RIM_Y - 50.0), (UX - 20.0, APEX_Y + 2.0), (UX, APEX_Y)),
        ((UX + 20.0, APEX_Y + 2.0), (UX + 42.0, RIM_Y - 50.0), (UX + 46.0, RIM_Y)),
        ((UX + 18.0, RIM_Y - 12.0), (UX - 18.0, RIM_Y - 12.0), (UX - 46.0, RIM_Y)),
    ], True)
    umb_right_panel = mp.path_from_cubics((UX + 46.0, RIM_Y), [
        ((UX + 42.0, RIM_Y - 50.0), (UX + 20.0, APEX_Y + 2.0), (UX, APEX_Y)),
        ((UX + 56.0, APEX_Y), (UX + 122.0, RIM_Y - 60.0), (UX + 134.0, RIM_Y)),
        ((UX + 104.0, RIM_Y - 12.0), (UX + 72.0, RIM_Y - 12.0), (UX + 46.0, RIM_Y)),
    ], True)

    # ==========================================================================
    # 2. CURVAS DO GUARDA-CHUVA (Identicas ao Meia-Sombra!)
    # ==========================================================================
    umb_rot = mp.kf_1d([
        (0,   12.0),
        (36,  12.0),
        (50, -31.0),
        (58, -28.0),
        (90, -25.0),
        (114,-30.0),
        (126,-28.0),
        (140, 12.0),
        (150, 12.0),
    ])

    canopy_scale = mp.kf_vec([
        (0,   [14.0, 135.0]),
        (44,  [14.0, 135.0]),
        (52,  [108.0, 104.0]),
        (58,  [98.0, 99.0]),
        (63,  [100.0, 100.0]),
        (122, [100.0, 100.0]),
        (132, [14.0, 135.0]),
        (150, [14.0, 135.0]),
    ])

    # ==========================================================================
    # 3. CAMINHADA SUAVE + FLOR MANDACARU NASCENDO COMO AVISO DE CHUVA!
    # ==========================================================================
    leg_l_sh, leg_r_sh = mp.shapes_legs("neutro")
    leg_l_rot = sample_1d(lambda u: 16.0 * math.sin(10.0 * math.pi * u), op, step=2)
    leg_l_pos = sample_vec(lambda u: (233.0, 395.0 - 8.0 * max(0.0, math.cos(10.0 * math.pi * u))), op, step=2, is_pos=True)
    leg_r_rot = sample_1d(lambda u: -16.0 * math.sin(10.0 * math.pi * u), op, step=2)
    leg_r_pos = sample_vec(lambda u: (279.0, 395.0 - 8.0 * max(0.0, -math.cos(10.0 * math.pi * u))), op, step=2, is_pos=True)

    body_rot = sample_1d(lambda u: 2.0 * math.sin(10.0 * math.pi * u), op, step=2)
    body_scale = sample_vec(lambda u: (
        100.0 + 1.4 * math.cos(20.0 * math.pi * u),
        100.0 - 1.4 * math.cos(20.0 * math.pi * u),
    ), op, step=2, is_pos=False)
    root_pos = sample_vec(lambda u: (MASCOT_GROUND_X, MASCOT_GROUND_Y - 5.0 * abs(math.sin(5.0 * math.pi * u))), op, step=2, is_pos=True)

    # Flor Mandacaru brota em t=18..34 como sinal de chuva e fecha suave em t=136..148!
    def flor_sc_fn(u):
        t = u * op
        if t < 18.0: return (0.0, 0.0)
        if t < 34.0:
            s = 100.0 * spring_pop((t - 18.0) / 16.0, overshoot=0.16)
            return (s, s)
        if t < 136.0: return (100.0, 100.0)
        if t < 148.0:
            s = 100.0 * (1.0 - smoothstep(136.0, 148.0, t))
            return (s, s)
        return (0.0, 0.0)

    def flor_rot_fn(u):
        t = u * op
        if t < 18.0: return -20.0
        if t < 34.0: return -20.0 + 20.0 * spring_pop((t - 18.0) / 16.0, overshoot=0.18)
        if t < 136.0: return 4.0 * math.sin(6.0 * math.pi * u)
        return -15.0 * smoothstep(136.0, 148.0, t)

    # ==========================================================================
    # 4. CHUVA DELICADA CAINDO SOBRE A COPA DO GUARDA-CHUVA (54..124f)!
    #    Copa aberta em 512x512 (MASCOT_SCALE=80%, X=274, Y=468, rot=-28 deg):
    #    Cobre x ~ 120..330, topo curvo em y ~ 62..135!
    # ==========================================================================
    rain_layers = []
    canopy_drops = [
        (134, 24, 132, 54),
        (178, 18, 96,  60),
        (222, 14, 72,  56),
        (268, 18, 66,  63),
        (312, 22, 76,  58),
    ]
    for idx, (rx, ry0, ry_hit, ts) in enumerate(canopy_drops):
        dur = 18
        streak = mp.poly_path([(0, -7.5), (0, 7.5)], False)
        sh_d = [mp.shape_stroke(streak, "#5CC8F8", 3.4, nm=f"rn{idx}")]

        def r_pos(u, _rx=rx, _ry0=ry0, _ry1=ry_hit, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= 126.0:
                f = ((t - _ts) % _dur) / float(_dur)
                return (_rx - 5.0 * f, _ry0 + (_ry1 - _ry0) * (f ** 1.15))
            return (_rx, _ry0)

        def r_op(u, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= 126.0:
                f = ((t - _ts) % _dur) / float(_dur)
                if f < 0.15: return 90.0 * (f / 0.15)
                if f > 0.78: return 90.0 * ((1.0 - f) / 0.22)
                return 90.0
            return 0.0

        rain_layers.append(mp.make_layer(
            40 + idx, f"gota_copa_{idx}", op, sh_d, anchor=(0, 0),
            pos=sample_vec(r_pos, op, step=2, is_pos=True),
            rot=7,
            opacity=sample_1d(r_op, op, step=2),
        ))

    # 2 gotas laterais bem afastadas fora do guarda-chuva (x=76 e x=436)
    for idx, (rx, ry0, ry1, ts) in enumerate([(76, 46, 398, 58), (436, 52, 398, 66)]):
        dur = 24
        streak = mp.poly_path([(0, -8), (0, 8)], False)
        sh_d = [mp.shape_stroke(streak, "#5CC8F8", 3.2, nm=f"sl{idx}")]

        def sr_pos(u, _rx=rx, _ry0=ry0, _ry1=ry1, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= 126.0:
                f = ((t - _ts) % _dur) / float(_dur)
                return (_rx - 7.0 * f, _ry0 + (_ry1 - _ry0) * f)
            return (_rx, _ry0)

        def sr_op(u, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= 126.0:
                f = ((t - _ts) % _dur) / float(_dur)
                if f < 0.15: return 82.0 * (f / 0.15)
                if f > 0.80: return 82.0 * ((1.0 - f) / 0.20)
                return 82.0
            return 0.0

        rain_layers.append(mp.make_layer(
            48 + idx, f"gota_lado_{idx}", op, sh_d, anchor=(0, 0),
            pos=sample_vec(sr_pos, op, step=2, is_pos=True),
            rot=6,
            opacity=sample_1d(sr_op, op, step=2),
        ))

    # ==========================================================================
    # 5. ROSTINHO EXPRESSIVO (Normal -> surpreso com flor -> feliz ^ ^ na chuva!)
    # ==========================================================================
    cheek_l = mp.ellipse_path(212, 342, 8.5, 4.8)
    cheek_r = mp.ellipse_path(296, 342, 8.5, 4.8)
    cheeks = [mp.shape_fill(cheek_l, C_CHEEK, 55, nm="chl"), mp.shape_fill(cheek_r, C_CHEEK, 55, nm="chr")]

    def eye_look_pos(u):
        t = u * op
        if 22.0 <= t <= 42.0:
            f = math.sin(math.pi * (t - 22.0) / 20.0)
            return (254.0 + 4.5 * f, 328.0 - 4.5 * f)
        return (254.0, 328.0)

    def e_hap_op(u): return 100.0 if 52.0 <= u * op <= 130.0 else 0.0
    def e_norm_op(u): return 100.0 - e_hap_op(u)
    def m_surp_op(u): return 100.0 if 24.0 <= u * op <= 40.0 else 0.0
    def m_laugh_op(u): return 100.0 if 52.0 <= u * op <= 130.0 else 0.0
    def m_smile_op(u):
        t = u * op
        return 0.0 if (24.0 <= t <= 40.0 or 52.0 <= t <= 130.0) else 100.0

    gshadow_scale = mp.kf_vec([(0, [80, 80]), (46, [80, 80]), (54, [94, 88]), (122, [94, 88]), (132, [80, 80]), (150, [80, 80])])

    # MESMA HIERARQUIA EXATA DO MEIA-SOMBRA (garantindo 100% fidelidade!)
    layers = rain_layers + [
        # 1. Copa do guarda-chuva (identica ao Meia-Sombra!)
        mp.make_layer(1, "guarda_chuva_copa", op, [
            mp.shape_fill(umb_canopy_full, C_UMB_1, nm="u_bg_terra"),
            mp.shape_fill(umb_center_panel, C_UMB_2, nm="u_mid_cream"),
            mp.shape_fill(umb_right_panel, C_UMB_3, nm="u_right_teal"),
            mp.shape_stroke(umb_center_panel, mp.C_INK, 3.6, nm="u_seam1"),
            mp.shape_stroke(umb_canopy_full, mp.C_INK, 5.2, nm="u_outline"),
        ], anchor=(UX, APEX_Y), scale=canopy_scale, parent=18),

        # 2. Flor Mandacaru modular (NA FRENTE do cabo!)
        mp.make_layer(7, "flor", op, flor_orig, anchor=mp.DAISY_ANCHOR, scale=sample_vec(flor_sc_fn, op, step=2, is_pos=False), rot=sample_1d(flor_rot_fn, op, step=2), parent=19, already_lottie_order=True),

        # 3. Rostinho no vaso
        mp.make_layer(8, "olhos_feliz", op, cheeks + mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=sample_1d(e_hap_op, op, step=2), parent=19),
        mp.make_layer(9, "olhos_normal", op, mp.shapes_eyes("normal"), anchor=(254, 328), pos=sample_vec(eye_look_pos, op, step=2, is_pos=True), opacity=sample_1d(e_norm_op, op, step=2), parent=19),
        mp.make_layer(22, "boca_risada", op, mp.shapes_mouth("risada"), anchor=(254, 348), opacity=sample_1d(m_laugh_op, op, step=2), parent=19),
        mp.make_layer(23, "boca_surpresa", op, mp.shapes_mouth("surpresa"), anchor=(254, 348), opacity=sample_1d(m_surp_op, op, step=2), parent=19),
        mp.make_layer(24, "boca_sorriso", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), opacity=sample_1d(m_smile_op, op, step=2), parent=19),

        # 4. Core oficial do Mandu (NA FRENTE do cabo do guarda-chuva!)
        mp.make_layer(10, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=19),
        mp.make_layer(11, "cacto", op, mp.shapes_cactus(), anchor=(254, 240), parent=19),
        mp.make_layer(12, "vaso", op, mp.shapes_pot_body(), anchor=(254, 340), parent=19),

        # 5. Mao segurando o cabo NA FRENTE do cabo em (367, 292)!
        mp.make_layer(13, "mao_segurando_cabo", op, [mp.shape_fill(hand_right_hold, mp.C_INK, nm="hand_grip")], anchor=(328, 326), parent=19),

        # 6. Cabo de madeira + gancho J (ATRAS do cacto & flor!)
        mp.make_layer(14, "guarda_chuva_cabo", op, [
            mp.shape_stroke(umb_pole, mp.C_INK, 8.6, nm="pole_st"),
            mp.shape_stroke(umb_pole, C_WOOD, 4.2, nm="pole_wood"),
            mp.shape_stroke(umb_hook, mp.C_INK, 8.6, nm="hook_st"),
            mp.shape_stroke(umb_hook, C_WOOD, 4.2, nm="hook_wood"),
        ], anchor=(UX, 292.0), parent=18),

        # 7. Bracos
        mp.make_layer(15, "braco_dir_cabo", op, [mp.shape_stroke(arm_right_hold, mp.C_INK, 6.0, nm="arm_r")], anchor=(328, 326), parent=19),
        mp.make_layer(16, "braco_esq_cintura", op, [mp.shape_stroke(arm_left_hip, mp.C_INK, 6.0, nm="arm_l")], anchor=(178, 326), parent=19),

        # 8. Pernas caminhando + sombra transparente
        mp.make_layer(17, "perna_esq", op, leg_l_sh, anchor=(233, 395), pos=leg_l_pos, rot=leg_l_rot, parent=20),
        mp.make_layer(25, "perna_dir", op, leg_r_sh, anchor=(279, 395), pos=leg_r_pos, rot=leg_r_rot, parent=20),
        mp.make_layer(21, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464), pos=(MASCOT_GROUND_X, 476), scale=gshadow_scale),

        # Controladores Null
        mp.make_null(18, "guarda_chuva_ctrl", op, anchor=(UX, 292.0), rot=umb_rot, parent=19),
        mp.make_null(19, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, scale=body_scale, parent=20),
        mp.make_null(20, "mascote_root", op, anchor=(254, 446), pos=root_pos, scale=(MASCOT_SCALE, MASCOT_SCALE)),
    ]

    doc = mp.build_lottie_doc("kaktu_chuva_guardachuva", op, layers)
    assert doc["assets"] == []
    assert any(l.get("nm") == "flor" for l in doc["layers"])
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    kb = round(os.path.getsize(OUT_JSON) / 1024.0, 1)
    print(f"  [OK] lottie/luminosidade/kaktu_chuva_guardachuva.json ({kb} KB)")
    return doc, skins_full, kb


def build_preview(doc, skins_full, kb):
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Estúdio Mandú — Chuva (Guarda-Chuva do Meia-Sombra)</title>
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
    <h1>☔ Chuva (Guarda-Chuva Meia-Sombra)</h1>
    <p>Exatamente o <strong>mesmo guarda-chuva listrado Kaktu com cabo de madeira do Meia-Sombra</strong>: Mandú caminha, a flor nasce como aviso, ele abre o guarda-chuva e a chuva leve cai sobre a copa enquanto ele sorri feliz!</p>
    <div class="row">
      <span class="chip">kaktu_chuva_guardachuva.json</span>
      <span class="chip">{kb} KB</span>
      <span class="chip">Loop 5,0s · 30 fps</span>
      <span class="chip">Fundo Transparente</span>
    </div>
    <div class="row">
      <button id="bgBtn" onclick="cycleBg()">🎨 Fundo: Branco</button>
      <button id="spBtn" onclick="cycleSp()">⚡ 1x</button>
      <button id="ppBtn" onclick="togglePlay()">⏸ Pausar</button>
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
let anim = null, sid = "mandacaru_original", bg = 0, spI = 1, playing = true;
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
  if (!playing) anim.pause();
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
function togglePlay() {{ playing = !playing; if (anim) {{ playing ? anim.play() : anim.pause(); }} document.getElementById("ppBtn").textContent = playing ? "⏸ Pausar" : "▶ Reproduzir"; }}
function dl() {{
  const blob = new Blob([JSON.stringify(makeData())], {{type:"application/json"}});
  const u = URL.createObjectURL(blob); const a = document.createElement("a");
  a.href = u; a.download = "kaktu_chuva_guardachuva.json"; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
}}
renderPills(); load();
</script></body></html>"""
    with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_chuva_guardachuva.html")


if __name__ == "__main__":
    print("=== ESTUDIO MANDU — CHUVA COM GUARDA-CHUVA DO MEIA-SOMBRA ===")
    doc, skins, kb = build_chuva_meia_sombra_style()
    build_preview(doc, skins, kb)
    print("Pronto! Abra fabrica/preview_chuva_guardachuva.html no navegador.")
