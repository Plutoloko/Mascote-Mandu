"""
Estudio Mandu — Animacao #5 (v2): Mandacaru Avisou que Vai Chover! (kaktu_chuva_guardachuva.json)
Versao limpa, fluida e natural com 1 unico cabo reto, abertura unificada e gotas minimalistas:
  - 0..26f   : Mandu caminha alegre sem flor, levantando os pezinhos do chao
  - 26..44f  : A flor Mandacaru nasce como aviso de chuva + olharzinho surpreso fofo
  - 46..68f  : Braco direito no desenho oficial ergue e ABRE o guarda-chuva num movimento unico fluido
               (cabo 100% reto e inclinado naturalmente -17 deg sobre ele, sem dobras nem cone estranho!)
  - 70..148f : Gotinhas fininhas e delicadas sem contorno pesado caem e somem em cima da copa
  - 150..180f: Chuva cessa, guarda-chuva fecha, braco abaixa e flor recolhe p/ loop infinito perfeito (6.0s).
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


# ==============================================================================
# CURVAS HARMONICAS CONTINUAS
# ==============================================================================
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


def build_chuva_guardachuva_studio():
    op = 180  # 6.0s @ 30fps — 6 passadas fluidas em loop infinito perfeito!
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flor_orig = skins_full[0]["shapes"]

    leg_l_sh, leg_r_sh = mp.shapes_legs("neutro")
    arm_l_sh, arm_r_walk_sh = mp.shapes_arms("neutro")
    _, arm_r_wave_sh = mp.shapes_arms("aceno")  # Desenho natural oficial com mao erguida em (386, 263)!

    # ==========================================================================
    # 1. CAMINHADA FLUIDA (cacto 100% reto e firme, escala 82% com folga total!)
    # ==========================================================================
    def root_pos_fn(u):
        stride = abs(math.sin(6.0 * math.pi * u))
        return (248.0, 468.0 - 6.0 * stride)

    def root_rot_fn(u):
        return 2.2 * math.sin(6.0 * math.pi * u)

    def root_sc_fn(u):
        bob = 1.1 * math.cos(12.0 * math.pi * u)
        return (82.0 + bob * 0.6, 82.0 - bob * 0.6)

    root_ctrl = mp.make_null(
        100, "root_ctrl", op, anchor=(256, 456),
        pos=sample_vec(root_pos_fn, op, step=2, is_pos=True),
        rot=sample_1d(root_rot_fn, op, step=2),
        scale=sample_vec(root_sc_fn, op, step=2, is_pos=False),
    )
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=0, parent=100)

    # Pes levantando realmente do chao
    leg_l_rot = sample_1d(lambda u: 19.0 * math.sin(6.0 * math.pi * u), op, step=2)
    leg_l_pos = sample_vec(lambda u: (233.0, 395.0 - 9.5 * max(0.0, math.cos(6.0 * math.pi * u))), op, step=2, is_pos=True)
    leg_r_rot = sample_1d(lambda u: -19.0 * math.sin(6.0 * math.pi * u), op, step=2)
    leg_r_pos = sample_vec(lambda u: (279.0, 395.0 - 9.5 * max(0.0, -math.cos(6.0 * math.pi * u))), op, step=2, is_pos=True)

    # Braco esquerdo balanca alegre
    arm_l_rot = sample_1d(lambda u: -14.0 * math.sin(6.0 * math.pi * u), op, step=2)

    # Braco direito: troca limpa quando abaixado (t=46..50 e t=164..168) -> sobe natural p/ (386, 263)!
    arm_r_walk_rot = sample_1d(lambda u: 14.0 * math.sin(6.0 * math.pi * u), op, step=2)
    def arm_r_walk_op(u):
        t = u * op
        if t < 46.0: return 100.0
        if t < 50.0: return 100.0 * (1.0 - (t - 46.0) / 4.0)
        if t < 164.0: return 0.0
        if t < 168.0: return 100.0 * ((t - 164.0) / 4.0)
        return 100.0

    def arm_r_raise_rot(u):
        t = u * op
        if t < 46.0: return 92.0
        if t < 58.0: return 92.0 * (1.0 - smoothstep(46.0, 58.0, t))
        if t < 156.0: return 1.5 * math.sin(6.0 * math.pi * u)
        if t < 168.0: return 92.0 * smoothstep(156.0, 168.0, t)
        return 92.0

    def arm_r_raise_op(u):
        return 100.0 - arm_r_walk_op(u)

    # ==========================================================================
    # 2. FLOR MANDACARU NASCE COMO SINAL DE CHUVA (26..42f) + 2 BRILHOS!
    # ==========================================================================
    def flor_sc_fn(u):
        t = u * op
        if t < 26.0: return (0.0, 0.0)
        if t < 42.0:
            s = 100.0 * spring_pop((t - 26.0) / 16.0, overshoot=0.16)
            return (s, s)
        if t < 164.0: return (100.0, 100.0)
        if t < 176.0:
            s = 100.0 * (1.0 - smoothstep(164.0, 176.0, t))
            return (s, s)
        return (0.0, 0.0)

    def flor_rot_fn(u):
        t = u * op
        if t < 26.0: return -24.0
        if t < 42.0: return -24.0 + 24.0 * spring_pop((t - 26.0) / 16.0, overshoot=0.18)
        if t < 164.0: return 3.2 * math.sin(6.0 * math.pi * u)
        return -18.0 * smoothstep(164.0, 176.0, t)

    sparkle_layers = []
    for s_idx, (sx, sy, sr, dt) in enumerate([(348, 86, 10.5, 0), (356, 146, 8.0, 4)]):
        sh_sp = [mp.shape_fill(mp.star4_path(sx, sy, sr, sr * 0.34), mp.C_GOLD, nm=f"sp{s_idx}")]
        def sp_sc(u, _dt=dt):
            t = u * op
            t0 = 34.0 + _dt
            if t0 <= t <= t0 + 18.0:
                s = 110.0 * math.sin(math.pi * ((t - t0) / 18.0))
                return (s, s)
            return (0.0, 0.0)
        sparkle_layers.append(mp.make_layer(
            30 + s_idx, f"brilho_flor_{s_idx}", op, sh_sp, anchor=(sx, sy),
            scale=sample_vec(sp_sc, op, step=2, is_pos=False),
            parent=101,
        ))

    # ==========================================================================
    # 3. GUARDA-CHUVA COM 1 UNICO CABO RETO & ABERTURA LIMPA (-17 deg natural!)
    # ==========================================================================
    hand_pt = (386.0, 263.0)
    apex_pt = (386.0, -16.0)

    def umb_sc_fn(u):
        t = u * op
        if t < 50.0: return (0.0, 0.0)
        if t < 60.0:
            s = 100.0 * spring_pop((t - 50.0) / 10.0, overshoot=0.10)
            return (s, s)
        if t < 156.0: return (100.0, 100.0)
        if t < 166.0:
            s = 100.0 * (1.0 - smoothstep(156.0, 166.0, t))
            return (s, s)
        return (0.0, 0.0)

    def umb_rot_fn(u):
        return -17.0 + 1.5 * math.sin(6.0 * math.pi * u)

    umb_ctrl = mp.make_null(
        102, "umb_ctrl", op, anchor=hand_pt,
        rot=sample_1d(umb_rot_fn, op, step=2),
        scale=sample_vec(umb_sc_fn, op, step=2, is_pos=False),
        parent=100,
    )

    # Cabo 100% RETO + gancho J na mao (386, 263), filho de umb_ctrl (rotaciona junto -17 deg!)
    shaft = mp.poly_path([(386, 278), apex_pt], False)
    j_hook = mp.path_from_cubics((386, 276), [((386, 294), (402, 294), (402, 280))], False)
    pole_sh = [
        mp.shape_stroke(j_hook, mp.C_INK, 5.4, nm="jh"),
        mp.shape_stroke(shaft, mp.C_INK, 4.8, nm="sh"),
    ]

    # Copa minimalista simetrica em x=386 (abertura fluida num unico gesto 54..68f!)
    finial = mp.poly_path([apex_pt, (386, -25)], False)
    dome = mp.path_from_cubics((266, 34), [
        ((286, -12), (354, -16), apex_pt),
        ((418, -16), (486, -12), (506, 34)),
        ((476, 21), (448, 21), (426, 34)),
        ((400, 20), (372, 20), (346, 34)),
        ((324, 21), (296, 21), (266, 34)),
    ], True)
    mid_panel = mp.path_from_cubics((346, 34), [
        ((352, 0), (368, -16), apex_pt),
        ((404, -16), (420, 0), (426, 34)),
        ((400, 20), (372, 20), (346, 34)),
    ], True)
    dome_hi = mp.path_from_cubics((288, 18), [
        ((302, -4), (330, -12), (350, -14)),
        ((332, -6), (310, 6), (298, 20)),
    ], True)
    canopy_sh = [
        mp.shape_stroke(finial, mp.C_INK, 4.8, nm="fin"),
        mp.shape_fill(dome, mp.C_TEAL, nm="dm"),
        mp.shape_fill(mid_panel, mp.C_POT, nm="mp"),
        mp.shape_fill(dome_hi, mp.C_WHITE, 30, nm="hi"),
        mp.shape_stroke(dome, mp.C_INK, 4.8, nm="dms"),
    ]

    def canopy_sc_fn(u):
        t = u * op
        if t < 54.0: return (16.0, 110.0)
        if t < 68.0:
            p = spring_pop((t - 54.0) / 14.0, overshoot=0.14)
            return (16.0 + 84.0 * p, 110.0 - 10.0 * p)
        if t < 152.0:
            return (100.0 + 0.8 * math.sin(12.0 * math.pi * u), 100.0 - 0.8 * math.sin(12.0 * math.pi * u))
        if t < 162.0:
            f = smoothstep(152.0, 162.0, t)
            return (100.0 - 82.0 * f, 100.0 + 10.0 * f)
        return (18.0, 110.0)

    # ==========================================================================
    # 4. CHUVA LEVE E MINIMALISTA (riscos fininhos azul-ceu SEM contorno preto!)
    # ==========================================================================
    rain_layers = []
    canopy_drops = [
        (215, 36, 148, 72),
        (255, 28, 128, 78),
        (295, 22, 106, 74),
        (335, 26, 98, 81),
        (375, 34, 102, 76),
    ]
    for idx, (rx, ry0, ry_hit, ts) in enumerate(canopy_drops):
        dur = 18
        streak = mp.poly_path([(0, -7), (0, 7)], False)
        sh_d = [mp.shape_stroke(streak, "#5CC8F8", 3.2, nm=f"rn{idx}")]

        def r_pos(u, _rx=rx, _ry0=ry0, _ry1=ry_hit, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= _ts + 3.0 * _dur:
                f = ((t - _ts) % _dur) / float(_dur)
                return (_rx - 5.0 * f, _ry0 + (_ry1 - _ry0) * (f ** 1.15))
            return (_rx, _ry0)

        def r_op(u, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= min(148.0, _ts + 3.0 * _dur):
                f = ((t - _ts) % _dur) / float(_dur)
                if f < 0.15: return 88.0 * (f / 0.15)
                if f > 0.78: return 88.0 * ((1.0 - f) / 0.22)
                return 88.0
            return 0.0

        rain_layers.append(mp.make_layer(
            40 + idx, f"gota_copa_{idx}", op, sh_d, anchor=(0, 0),
            pos=sample_vec(r_pos, op, step=2, is_pos=True),
            rot=6,
            opacity=sample_1d(r_op, op, step=2),
        ))

    for idx, (rx, ry0, ry1, ts) in enumerate([(112, 52, 392, 76), (434, 58, 392, 84)]):
        dur = 26
        streak = mp.poly_path([(0, -8), (0, 8)], False)
        sh_d = [mp.shape_stroke(streak, "#5CC8F8", 3.0, nm=f"sl{idx}")]

        def sr_pos(u, _rx=rx, _ry0=ry0, _ry1=ry1, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= 148.0:
                f = ((t - _ts) % _dur) / float(_dur)
                return (_rx - 7.0 * f, _ry0 + (_ry1 - _ry0) * f)
            return (_rx, _ry0)

        def sr_op(u, _ts=ts, _dur=dur):
            t = u * op
            if _ts <= t <= 148.0:
                f = ((t - _ts) % _dur) / float(_dur)
                if f < 0.15: return 80.0 * (f / 0.15)
                if f > 0.80: return 80.0 * ((1.0 - f) / 0.20)
                return 80.0
            return 0.0

        rain_layers.append(mp.make_layer(
            48 + idx, f"gota_lado_{idx}", op, sh_d, anchor=(0, 0),
            pos=sample_vec(sr_pos, op, step=2, is_pos=True),
            rot=5,
            opacity=sample_1d(sr_op, op, step=2),
        ))

    # ==========================================================================
    # 5. ROSTINHO EXPRESSIVO (Normal -> curioso c/ flor -> feliz ^ ^ na chuva!)
    # ==========================================================================
    blush_l = mp.ellipse_path(208, 344, 9.5, 5.2)
    blush_r = mp.ellipse_path(300, 344, 9.5, 5.2)
    blushes = [mp.shape_fill(blush_l, mp.C_CORAL, 36, nm="bl"), mp.shape_fill(blush_r, mp.C_CORAL, 36, nm="br")]

    def eye_look_pos(u):
        t = u * op
        if 32.0 <= t <= 50.0:
            f = math.sin(math.pi * (t - 32.0) / 18.0)
            return (254.0 + 4.5 * f, 328.0 - 4.5 * f)
        return (254.0, 328.0)

    eye_blink_sc = sample_vec(lambda u: (104.0, 12.0) if 14.0 <= u * op <= 18.0 else (100.0, 100.0), op, step=2, is_pos=False)

    def e_hap_op(u): return 100.0 if 68.0 <= u * op <= 156.0 else 0.0
    def e_norm_op(u): return 100.0 - e_hap_op(u)
    def m_surp_op(u): return 100.0 if 33.0 <= u * op <= 49.0 else 0.0
    def m_smile_op(u): return 100.0 - m_surp_op(u)

    layers = rain_layers + sparkle_layers + [
        mp.make_layer(22, "guarda_chuva_copa", op, canopy_sh, anchor=apex_pt, scale=sample_vec(canopy_sc_fn, op, step=2, is_pos=False), parent=102),
        mp.make_layer(10, "flor", op, flor_orig, anchor=mp.DAISY_ANCHOR, scale=sample_vec(flor_sc_fn, op, step=2, is_pos=False), rot=sample_1d(flor_rot_fn, op, step=2), parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos_feliz", op, blushes + mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=sample_1d(e_hap_op, op, step=2), parent=100),
        mp.make_layer(8, "olhos_normal", op, mp.shapes_eyes("normal"), anchor=(254, 328), pos=sample_vec(eye_look_pos, op, step=2, is_pos=True), scale=eye_blink_sc, opacity=sample_1d(e_norm_op, op, step=2), parent=100),
        mp.make_layer(7, "boca_surpresa", op, mp.shapes_mouth("surpresa"), anchor=(254, 348), opacity=sample_1d(m_surp_op, op, step=2), parent=100),
        mp.make_layer(6, "boca_sorriso", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), opacity=sample_1d(m_smile_op, op, step=2), parent=100),
        mp.make_layer(5, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(4, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(3, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(12, "braco_esq", op, arm_l_sh, anchor=(178, 326), rot=arm_l_rot, parent=100),
        mp.make_layer(13, "braco_dir_caminha", op, arm_r_walk_sh, anchor=(328, 326), rot=arm_r_walk_rot, opacity=sample_1d(arm_r_walk_op, op, step=2), parent=100),
        mp.make_layer(14, "braco_dir_segura", op, arm_r_wave_sh, anchor=(328, 326), rot=sample_1d(arm_r_raise_rot, op, step=2), opacity=sample_1d(arm_r_raise_op, op, step=2), parent=100),
        mp.make_layer(20, "guarda_chuva_cabo", op, pole_sh, anchor=hand_pt, parent=102),
        mp.make_layer(2, "perna_esq", op, leg_l_sh, anchor=(233, 395), pos=leg_l_pos, rot=leg_l_rot, parent=100),
        mp.make_layer(1, "perna_dir", op, leg_r_sh, anchor=(279, 395), pos=leg_r_pos, rot=leg_r_rot, parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464), pos=[248, 464], scale=[86, 86]),
        umb_ctrl,
        cactus_ctrl,
        root_ctrl,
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
<title>Estúdio Mandú — Mandacaru Avisou que Vai Chover! (v2 Limpa)</title>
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
    <h1>☔ Mandacaru Avisou a Chuva!</h1>
    <p>Versão bem mais limpa e fluida: Mandú caminha sem flor, a <strong>flor nasce</strong> (sinal de chuva!), o braço ergue no desenho oficial segurando um <strong>cabo 100% reto</strong>, a copa abre num único movimento e riscos fininhos minimalistas de chuva caem sobre ela!</p>
    <div class="row">
      <span class="chip">kaktu_chuva_guardachuva.json</span>
      <span class="chip">{kb} KB</span>
      <span class="chip">Loop 6,0s · 30 fps</span>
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
    print("=== ESTUDIO MANDU — GERANDO CHUVA COM GUARDA-CHUVA (V2) ===")
    doc, skins, kb = build_chuva_guardachuva_studio()
    build_preview(doc, skins, kb)
    print("Pronto! Abra fabrica/preview_chuva_guardachuva.html no navegador.")
