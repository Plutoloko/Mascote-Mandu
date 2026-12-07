"""
Estudio Mandu — Animacao #6: Mandu Abraca Amigos Plantinhas (kaktu_abraca_plantinhas.json)
Campanha Marketplace (Kaktu Shop) — qualidade de estudio, fluidez real e 100% identidade Kaktu:
  - 0..42f   : Mandu segura um celularzinho minimalista ao lado (rosto 100% livre!) e da 3 cliques
               animados na tela (ondinhas de toque)
  - 40..56f  : PUUF! Duas nuvenzinhas fofas estouram e revelam 2 plantinhas amiguinhas no mesmo
               estilo vetorial Kaktu (uma Espada-de-Sao-Jorge e um Ipe Amarelo pequenos, com rostinho no vaso!)
  - 56..126f : As amiguinhas chegam bem pertinho se encostando no Mandu; os bracinhos dele passam
               POR TRAS envolvendo as duas num abraco quentinho (maozinhas na lateral) + coracaozinho subindo!
  - 126..180f: Abraco solta suave, mini puuf recolhe as amiguinhas e o celular volta p/ loop infinito (6.0s).
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

OUT_JSON = os.path.join(REPO_ROOT, "lottie", "interacoes", "kaktu_abraca_plantinhas.json")
PREVIEW_HTML = os.path.join(SCRIPT_DIR, "preview_abraca_plantinhas.html")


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


# ==============================================================================
# PLANTINHAS AMIGAS NO MESMO ESTILO VETORIAL LIMPO DO MANDU!
# ==============================================================================
def _sword_leaf(cx, base_y, h, w, lean_x=0.0):
    """Folha pontuda lanceolada da Espada-de-Sao-Jorge saindo de (cx, base_y)."""
    tip_x = cx + lean_x
    tip_y = base_y - h
    mid_y = base_y - h * 0.48
    mx = cx + lean_x * 0.42
    return mp.path_from_cubics((cx - w * 0.42, base_y), [
        ((mx - w * 0.92, mid_y + h * 0.14), (mx - w * 0.68, mid_y - h * 0.22), (tip_x, tip_y)),
        ((mx + w * 0.68, mid_y - h * 0.22), (mx + w * 0.92, mid_y + h * 0.14), (cx + w * 0.42, base_y)),
        ((cx + w * 0.15, base_y + 2.0), (cx - w * 0.15, base_y + 2.0), (cx - w * 0.42, base_y)),
    ], True)


def shapes_friend_plant(kind="espada"):
    """Desenhada centrada em (0, 0) na base do vaso para animar limpo com pivo (0, 0)."""
    # Cores harmonizadas com a paleta Kaktu
    if kind == "espada":
        c_pot, c_sh, c_hi = "#F3CFA4", "#DCAA78", "#FDE8CD"
    else:
        c_pot, c_sh, c_hi = "#F2A87C", "#D68557", "#FBD0B3"

    # Perninhas & pezinhos fofos
    ll = mp.poly_path([(-11, -2), (-11, 14)], False)
    lr = mp.poly_path([(11, -2), (11, 14)], False)
    fl = mp.ellipse_path(-15, 16, 9.5, 4.8)
    fr = mp.ellipse_path(15, 16, 9.5, 4.8)

    # Vaso com terra, sombra lateral, brilho e borda (mesma linguagem do vaso do Mandu!)
    soil = mp.ellipse_path(0, -64, 34, 6.5)
    pb = mp.path_from_cubics((-36, -54), [
        ((-12, -50), (12, -50), (36, -54)),
        ((30, -24), (26, -10), (22, -2)),
        ((10, 4), (-10, 4), (-22, -2)),
        ((-26, -10), (-30, -24), (-36, -54)),
    ], True)
    pb_sh = mp.path_from_cubics((24, -52), [
        ((30, -53), (33, -53), (35, -53)),
        ((29, -24), (25, -10), (21, -2)),
        ((17, 2), (12, 3), (9, 2)),
        ((16, -18), (20, -34), (24, -52)),
    ], True)
    pb_hi = mp.ellipse_path(-21, -28, 3.2, 13.0, rot_deg=-8)
    rim = mp.path_from_cubics((-40, -66), [
        ((-18, -61), (18, -61), (40, -66)),
        ((41, -60), (40, -54), (38, -51)),
        ((18, -47), (-18, -47), (-38, -51)),
        ((-40, -54), (-41, -60), (-40, -66)),
    ], True)

    # Plantinha no topo: Espada-de-Sao-Jorge pequena OU Ipe Amarelo pequeno!
    plant_sh = []
    if kind == "espada":
        # 5 folhas pontudas em leque (borda amarelo-limao iconica + miolo verde-escuro + listras sutis)
        swords = [
            # (cx, h, w, lean_x, cor_miolo)
            (-16, 52, 11.0, -14.0, "#2F7456"),
            ( 16, 54, 11.0,  14.0, "#2F7456"),
            ( -7, 64, 11.5,  -6.5, "#398664"),
            (  8, 62, 11.5,   7.0, "#398664"),
            (  0, 74, 12.5,   0.0, "#439771"),
        ]
        for idx, (cx, h, w, lean, col_in) in enumerate(swords):
            outer_p = _sword_leaf(cx, -63, h, w, lean)
            inner_p = _sword_leaf(cx, -63, h * 0.90, w * 0.64, lean * 0.90)
            # Listrinhas transversais sutis da Espada-de-Sao-Jorge
            stripes = []
            for frac in (0.34, 0.56, 0.74):
                sy = -63 - h * frac
                sx = cx + lean * (frac * 0.88)
                sw = w * (0.48 if frac < 0.65 else 0.30)
                stripes.append(mp.shape_stroke(
                    mp.poly_path([(sx - sw, sy + 1.2), (sx + sw, sy - 1.2)], False),
                    "#62B48D", 2.0, nm=f"es_st{idx}_{int(frac*10)}"
                ))
            plant_sh.extend([
                mp.shape_fill(outer_p, "#E5CF58", nm=f"es_b{idx}"),
                mp.shape_fill(inner_p, col_in, nm=f"es_i{idx}"),
                *stripes,
                mp.shape_stroke(outer_p, mp.C_INK, 3.6, nm=f"es_o{idx}"),
            ])
    else:
        # Ipe Amarelo pequeno (tronquinho marrom com galhos + copa fofinha de flores amarelo-ouro!)
        trunk = mp.path_from_cubics((-6, -62), [
            ((-5, -76), (-4, -88), (-7, -99)),
            ((-3, -102), (3, -102), (7, -99)),
            ((4, -88), (5, -76), (6, -62)),
            ((2, -60), (-2, -60), (-6, -62)),
        ], True)
        branch_l = mp.path_from_cubics((-2, -88), [((-10, -94), (-16, -98), (-20, -102))], False)
        branch_r = mp.path_from_cubics((2, -90), [((10, -95), (16, -99), (20, -103))], False)

        # 2 folhinhas verdes discretas na base da copa
        lf_l = mp.ellipse_path(-20, -96, 8.5, 4.5, rot_deg=-24)
        lf_r = mp.ellipse_path(21, -96, 8.5, 4.5, rot_deg=24)

        # Copa florida de Ipe Amarelo em 2 passos (contorno continuo sem linhas cruzadas internas!)
        canopy = [
            (-22, -110, 17, 15, "#F9B816"),
            ( 22, -110, 17, 15, "#F9B816"),
            (-11, -123, 18, 16, "#FFD13B"),
            ( 12, -123, 18, 16, "#FFD13B"),
            (  0, -113, 21, 17, "#FFC726"),
            (  0, -129, 16, 14, "#FFE066"),
        ]
        canopy_out = [
            mp.shape_stroke(mp.ellipse_path(x, y, rx, ry), mp.C_INK, 7.6, nm=f"ip_o{i}")
            for i, (x, y, rx, ry, _) in enumerate(canopy)
        ]
        canopy_fill = [
            mp.shape_fill(mp.ellipse_path(x, y, rx, ry), col, nm=f"ip_f{i}")
            for i, (x, y, rx, ry, col) in enumerate(canopy)
        ]
        # Cachinhos de flores / textura suave de Ipe na copa
        blossoms = [
            (-18, -113, 4.2, "#FFF2A8"),
            ( 16, -114, 4.0, "#FFF2A8"),
            ( -3, -126, 4.5, "#FFF5BD"),
            (  9, -108, 3.8, "#E8990C"),
            (-10, -106, 3.6, "#E8990C"),
            (  2, -116, 4.2, "#FFF2A8"),
        ]
        blossom_sh = [
            mp.shape_fill(mp.ellipse_path(bx, by, br, br), bc, nm=f"ip_bl{i}")
            for i, (bx, by, br, bc) in enumerate(blossoms)
        ]
        plant_sh = [
            mp.shape_fill(trunk, "#8C583A", nm="ip_tr"),
            mp.shape_stroke(trunk, mp.C_INK, 3.6, nm="ip_trs"),
            mp.shape_stroke(branch_l, "#6E432B", 4.2, nm="ip_brl"),
            mp.shape_stroke(branch_r, "#6E432B", 4.2, nm="ip_brr"),
            mp.shape_fill(lf_l, "#4E9F72", nm="ip_ll"), mp.shape_stroke(lf_l, mp.C_INK, 3.2, nm="ip_lls"),
            mp.shape_fill(lf_r, "#4E9F72", nm="ip_lr"), mp.shape_stroke(lf_r, mp.C_INK, 3.2, nm="ip_lrs"),
        ] + canopy_out + canopy_fill + blossom_sh

    # Rostinho super fofo (^ ^ + bochechinhas + sorriso!)
    el = mp.path_from_cubics((-18, -30), [((-15, -36), (-7, -36), (-4, -30))], False)
    er = mp.path_from_cubics((4, -30), [((7, -36), (15, -36), (18, -30))], False)
    bl = mp.ellipse_path(-22, -23, 5.5, 3.0)
    br = mp.ellipse_path(22, -23, 5.5, 3.0)
    mo = mp.path_from_cubics((-7, -21), [((-3, -14), (3, -14), (7, -21))], False)

    return [
        mp.shape_stroke(ll, mp.C_INK, 4.8, nm="ll"), mp.shape_fill(fl, mp.C_INK, nm="fl"),
        mp.shape_stroke(lr, mp.C_INK, 4.8, nm="lr"), mp.shape_fill(fr, mp.C_INK, nm="fr"),
        mp.shape_fill(soil, mp.C_SOIL, nm="sl"),
    ] + plant_sh + [
        mp.shape_fill(pb, c_pot, nm="pb"),
        mp.shape_fill(pb_sh, c_sh, nm="pbsh"),
        mp.shape_fill(pb_hi, c_hi, 80, nm="pbhi"),
        mp.shape_stroke(pb, mp.C_INK, 4.2, nm="pbs"),
        mp.shape_fill(rim, c_pot, nm="rm"),
        mp.shape_stroke(rim, mp.C_INK, 4.2, nm="rms"),
        mp.shape_fill(bl, mp.C_CORAL, 36, nm="bl"), mp.shape_fill(br, mp.C_CORAL, 36, nm="br"),
        mp.shape_stroke(el, mp.C_INK, 3.6, nm="el"), mp.shape_stroke(er, mp.C_INK, 3.6, nm="er"),
        mp.shape_stroke(mo, mp.C_INK, 3.6, nm="mo"),
    ]


def shapes_puff_cloud():
    """Nuvenzinha branca fofa centrada em (0, 0) para o efeito PUUF!"""
    blobs = [(0, 0, 26), (-22, 6, 19), (22, 6, 19), (-12, -15, 18), (13, -14, 17)]
    out = [mp.shape_stroke(mp.ellipse_path(x, y, r, r), mp.C_INK, 5.4, nm=f"po{i}") for i, (x, y, r) in enumerate(blobs)]
    out += [mp.shape_fill(mp.ellipse_path(x, y, r, r), mp.C_WHITE, nm=f"pf{i}") for i, (x, y, r) in enumerate(blobs)]
    return out


def build_abraca_plantinhas_studio():
    op = 180  # 6.0s @ 30fps — celular -> 3 cliques -> PUUF -> abraco quentinho -> loop infinito!
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flor_orig = skins_full[0]["shapes"]

    leg_l_sh, leg_r_sh = mp.shapes_legs("neutro")
    arm_l_n, arm_r_n = mp.shapes_arms("neutro")

    # ==========================================================================
    # 1. MANDU NO CENTRO (escala 76% -> 82px de margem segura nos dois lados!)
    # ==========================================================================
    def root_pos_fn(u):
        t = u * op
        breath = 2.0 * math.sin(2.0 * math.pi * u)
        hug_sway = 2.2 * math.sin(4.0 * math.pi * (t - 64.0) / 56.0) if 64.0 <= t <= 120.0 else 0.0
        return (256.0 + hug_sway, 448.0 + breath)

    def root_sc_fn(u):
        t = u * op
        # Aperto fofo durante o abraco (62..120f)
        hug = smoothstep(58.0, 68.0, t) * (1.0 - smoothstep(116.0, 126.0, t))
        return (76.0 + 2.0 * hug, 76.0 - 1.5 * hug)

    def root_rot_fn(u):
        t = u * op
        if 64.0 <= t <= 122.0:
            f = (t - 64.0) / 58.0
            return 2.2 * math.sin(4.0 * math.pi * f) * math.sin(math.pi * f)
        return 0.0

    root_ctrl = mp.make_null(
        100, "root_ctrl", op, anchor=(256, 456),
        pos=sample_vec(root_pos_fn, op, step=2, is_pos=True),
        scale=sample_vec(root_sc_fn, op, step=2, is_pos=False),
        rot=sample_1d(root_rot_fn, op, step=2),
    )
    # Cacto 100% reto e firme dentro do vaso!
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=0, parent=100)

    # ==========================================================================
    # 2. CELULARZINHO AO LADO ESQUERDO (ROSTO 100% LIVRE!) + 3 CLIQUES NA TELA
    # ==========================================================================
    # Braco esquerdo segurando o celular a esquerda (x=140, y=342) — longe do rosto!
    arm_l_phone = [
        mp.shape_stroke(mp.path_from_cubics((178, 326), [((158, 336), (146, 344), (142, 352))], False), mp.C_INK, 6.0, nm="alp"),
        mp.shape_fill(mp.ellipse_path(140, 354, 9.0, 10.5, 16), mp.C_INK, nm="hlp"),
    ]
    # Celular minimalista centrado em (136, 332), inclinado +12 deg
    ph_body = mp.path_from_cubics((120, 304), [
        ((134, 301), (146, 302), (154, 306)),
        ((155, 326), (153, 346), (150, 358)),
        ((138, 362), (124, 361), (116, 356)),
        ((115, 336), (117, 316), (120, 304)),
    ], True)
    ph_scr = mp.poly_path([(123, 310), (149, 312), (146, 350), (120, 348)], True)
    ph_ico = mp.ellipse_path(135, 330, 6.5, 6.5)
    phone_sh = [
        mp.shape_fill(ph_body, mp.C_INK, nm="ph"),
        mp.shape_fill(ph_scr, "#E6F4F2", nm="scr"),
        mp.shape_fill(ph_ico, mp.C_TEAL, nm="ico"),
    ]

    def phone_sc_fn(u):
        t = u * op
        if t < 42.0:
            # Mini pulso em cada clique (t=12, 22, 32)!
            tap = sum(9.0 * math.exp(-((t - tc) / 2.2) ** 2) for tc in [12.0, 22.0, 32.0])
            return (100.0 + tap, 100.0 + tap)
        if t < 50.0:
            s = 100.0 * (1.0 - smoothstep(42.0, 50.0, t))
            return (s, s)
        if t < 156.0:
            return (0.0, 0.0)
        if t < 168.0:
            s = 100.0 * spring_pop((t - 156.0) / 12.0, overshoot=0.12)
            return (s, s)
        return (100.0, 100.0)

    # Ondinha de toque (3 cliques rapidos em t=12, 22, 32!)
    tap_ring_sh = [mp.shape_stroke(mp.ellipse_path(135, 330, 14, 14), mp.C_POT, 3.0, nm="tr")]
    def tap_sc_fn(u):
        t = u * op
        for tc in [12.0, 22.0, 32.0]:
            if tc <= t <= tc + 8.0:
                s = 30.0 + 110.0 * ((t - tc) / 8.0)
                return (s, s)
        return (30.0, 30.0)
    def tap_op_fn(u):
        t = u * op
        for tc in [12.0, 22.0, 32.0]:
            if tc <= t <= tc + 8.0:
                return 95.0 * (1.0 - (t - tc) / 8.0)
        return 0.0

    # ==========================================================================
    # 3. BRACOS DO ABRACO — PASSAM POR TRAS DAS AMIGUINHAS + MAOZINHAS NA FRENTE
    #    (Envolvendo cada plantinha pelas costas com a maozinha abracando a lateral!)
    # ==========================================================================
    arm_l_hug_back = [
        mp.shape_stroke(mp.path_from_cubics((178, 326), [((136, 314), (104, 326), (90, 362))], False), mp.C_INK, 6.4, nm="alh"),
    ]
    hand_l_hug_front = [
        mp.shape_fill(mp.ellipse_path(90, 366, 9.5, 10.5, 22), mp.C_INK, nm="hlh"),
    ]
    arm_r_hug_back = [
        mp.shape_stroke(mp.path_from_cubics((328, 326), [((370, 314), (402, 326), (416, 362))], False), mp.C_INK, 6.4, nm="arh"),
    ]
    hand_r_hug_front = [
        mp.shape_fill(mp.ellipse_path(416, 366, 9.5, 10.5, -22), mp.C_INK, nm="hrh"),
    ]

    def hug_arm_op(u):
        t = u * op
        return 100.0 * smoothstep(54.0, 60.0, t) * (1.0 - smoothstep(122.0, 128.0, t))
    def phone_arm_op(u):
        t = u * op
        return 100.0 * (1.0 - smoothstep(46.0, 52.0, t) * (1.0 - smoothstep(154.0, 160.0, t)))
    def neutral_arm_l_op(u):
        return max(0.0, 100.0 - hug_arm_op(u) - phone_arm_op(u))
    def neutral_arm_r_op(u):
        return max(0.0, 100.0 - hug_arm_op(u))

    hug_l_rot = sample_1d(lambda u: 16.0 * (1.0 - smoothstep(54.0, 66.0, u * op)) + 16.0 * smoothstep(118.0, 128.0, u * op), op, step=2)
    hug_r_rot = sample_1d(lambda u: -16.0 * (1.0 - smoothstep(54.0, 66.0, u * op)) - 16.0 * smoothstep(118.0, 128.0, u * op), op, step=2)

    # ==========================================================================
    # 4. AS 2 PLANTINHAS AMIGAS + EFEITO PUUF!
    #    Surgem em x=116 e x=396 (t=42..54) -> chegam pertinho no abraco (x=158 e x=354, t=58..122)!
    # ==========================================================================
    def friend_anim(x_out, x_hug, lean_hug, t_delay=0.0):
        def pos_fn(u):
            t = u * op
            w = smoothstep(56.0, 68.0, t) * (1.0 - smoothstep(118.0, 130.0, t))
            x = x_out + (x_hug - x_out) * w
            hop = 6.0 * math.sin(math.pi * w)
            return (x, 434.0 - hop)
        def rot_fn(u):
            t = u * op
            w = smoothstep(56.0, 68.0, t) * (1.0 - smoothstep(118.0, 130.0, t))
            return lean_hug * w
        def sc_fn(u):
            t = u * op
            t0 = 42.0 + t_delay
            if t < t0: return (0.0, 0.0)
            if t < t0 + 12.0:
                s = 100.0 * spring_pop((t - t0) / 12.0, overshoot=0.16)
                return (s, s)
            if t < 138.0: return (100.0, 100.0)
            if t < 148.0:
                s = 100.0 * (1.0 - smoothstep(138.0, 148.0, t))
                return (s, s)
            return (0.0, 0.0)
        return sample_vec(pos_fn, op, step=2, is_pos=True), sample_1d(rot_fn, op, step=2), sample_vec(sc_fn, op, step=2, is_pos=False)

    fl_pos, fl_rot, fl_sc = friend_anim(116.0, 158.0, 10.0, t_delay=0.0)
    fr_pos, fr_rot, fr_sc = friend_anim(396.0, 354.0, -10.0, t_delay=3.0)

    # Nuvenzinhas de PUUF na entrada (38..50f) e na saida (138..150f)!
    def make_puff_layer(ind, px, py):
        def sc_fn(u):
            t = u * op
            for t0 in [38.0, 138.0]:
                if t0 <= t <= t0 + 12.0:
                    f = (t - t0) / 12.0
                    s = 30.0 + 105.0 * spring_pop(min(1.0, f * 1.3), overshoot=0.12)
                    return (s, s)
            return (0.0, 0.0)
        def op_fn(u):
            t = u * op
            for t0 in [38.0, 138.0]:
                if t0 <= t <= t0 + 12.0:
                    f = (t - t0) / 12.0
                    if f < 0.28: return 95.0 * (f / 0.28)
                    return 95.0 * (1.0 - (f - 0.28) / 0.72)
            return 0.0
        return mp.make_layer(ind, f"puuf_{ind}", op, shapes_puff_cloud(), anchor=(0, 0), pos=[px, py],
                             scale=sample_vec(sc_fn, op, step=2, is_pos=False),
                             opacity=sample_1d(op_fn, op, step=2))

    # Coracaozinho coral flutuando acima do abraco (70..124f)!
    ht_sh = [mp.shape_fill(mp.heart_path(0, 0, 1.35), mp.C_CORAL, nm="h"), mp.shape_stroke(mp.heart_path(0, 0, 1.35), mp.C_INK, 2.4, nm="hs")]
    def ht_pos_fn(u):
        t = u * op
        if 70.0 <= t <= 124.0:
            f = (t - 70.0) / 54.0
            return (256.0 + 6.0 * math.sin(2.0 * math.pi * f), 124.0 - 46.0 * f)
        return (256.0, 124.0)
    def ht_sc_fn(u):
        t = u * op
        if t < 70.0: return (0.0, 0.0)
        if t < 82.0:
            s = 100.0 * spring_pop((t - 70.0) / 12.0, overshoot=0.18)
            return (s, s)
        if t < 114.0: return (100.0, 100.0)
        if t < 124.0:
            s = 100.0 * (1.0 - smoothstep(114.0, 124.0, t))
            return (s, s)
        return (0.0, 0.0)
    def ht_op_fn(u):
        t = u * op
        if 70.0 <= t <= 124.0:
            if t < 74.0: return 100.0 * ((t - 70.0) / 4.0)
            if t > 112.0: return 100.0 * (1.0 - (t - 112.0) / 12.0)
            return 100.0
        return 0.0

    # ==========================================================================
    # 5. ROSTINHO DO MANDU (Focado olhando pro celular -> Feliz ^ ^ no abraco!)
    # ==========================================================================
    blush_l = mp.ellipse_path(208, 344, 9.5, 5.2)
    blush_r = mp.ellipse_path(300, 344, 9.5, 5.2)
    blushes = [mp.shape_fill(blush_l, mp.C_CORAL, 40, nm="bl"), mp.shape_fill(blush_r, mp.C_CORAL, 40, nm="br")]

    # Olha levemente p/ esquerda enquanto clica no celular (0..44f)
    def eye_pos_fn(u):
        t = u * op
        w = 1.0 - smoothstep(38.0, 46.0, t) * (1.0 - smoothstep(154.0, 164.0, t))
        return (254.0 - 4.5 * w, 328.0 + 2.0 * w)

    def e_hap_op(u): return 100.0 if 58.0 <= u * op <= 128.0 else 0.0
    def e_norm_op(u): return 100.0 - e_hap_op(u)
    def m_laugh_op(u): return 100.0 if 58.0 <= u * op <= 128.0 else 0.0
    def m_smile_op(u): return 100.0 - m_laugh_op(u)

    # Sombra larga suave acompanhando o grupo
    sh_shadow_grp = [mp.shape_fill(mp.ellipse_path(256, 452, 168, 14), mp.C_INK, opacity=11, nm="sombra")]
    shadow_sc = sample_vec(lambda u: (
        70.0 + 30.0 * smoothstep(42.0, 54.0, u * op) * (1.0 - smoothstep(138.0, 148.0, u * op)),
        100.0,
    ), op, step=2, is_pos=False)

    # ORDEM LOTTIE:
    # - Coracao + Puufs no topo
    # - Maozinhas do abraco NA FRENTE da lateral externa do vaso (dando o aperto!)
    # - Amiguinhas (Espada-de-Sao-Jorge e Ipe Amarelo pequenos)
    # - Bracos do abraco POR TRAS das amiguinhas (envolvendo pelas costas!)
    # - Mandu completo com flor modular!
    layers = [
        mp.make_layer(45, "coracao_abraco", op, ht_sh, anchor=(0, 0), pos=sample_vec(ht_pos_fn, op, step=2, is_pos=True), scale=sample_vec(ht_sc_fn, op, step=2, is_pos=False), opacity=sample_1d(ht_op_fn, op, step=2)),
        make_puff_layer(43, 116, 386),
        make_puff_layer(44, 396, 386),
        mp.make_layer(38, "toque_tela", op, tap_ring_sh, anchor=(135, 330), scale=sample_vec(tap_sc_fn, op, step=2, is_pos=False), opacity=sample_1d(tap_op_fn, op, step=2), parent=100),
        mp.make_layer(37, "celular", op, phone_sh, anchor=(135, 332), scale=sample_vec(phone_sc_fn, op, step=2, is_pos=False), parent=100),
        mp.make_layer(36, "mao_abraco_esq", op, hand_l_hug_front, anchor=(178, 326), rot=hug_l_rot, opacity=sample_1d(hug_arm_op, op, step=2), parent=100),
        mp.make_layer(35, "mao_abraco_dir", op, hand_r_hug_front, anchor=(328, 326), rot=hug_r_rot, opacity=sample_1d(hug_arm_op, op, step=2), parent=100),
        mp.make_layer(31, "amiga_espada", op, shapes_friend_plant("espada"), anchor=(0, 0), pos=fl_pos, rot=fl_rot, scale=fl_sc),
        mp.make_layer(32, "amiga_ipe", op, shapes_friend_plant("ipe"), anchor=(0, 0), pos=fr_pos, rot=fr_rot, scale=fr_sc),
        mp.make_layer(29, "braco_abraco_esq", op, arm_l_hug_back, anchor=(178, 326), rot=hug_l_rot, opacity=sample_1d(hug_arm_op, op, step=2), parent=100),
        mp.make_layer(28, "braco_abraco_dir", op, arm_r_hug_back, anchor=(328, 326), rot=hug_r_rot, opacity=sample_1d(hug_arm_op, op, step=2), parent=100),
        mp.make_layer(10, "flor", op, flor_orig, anchor=mp.DAISY_ANCHOR, parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos_feliz", op, blushes + mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=sample_1d(e_hap_op, op, step=2), parent=100),
        mp.make_layer(8, "olhos_normal", op, mp.shapes_eyes("normal"), anchor=(254, 328), pos=sample_vec(eye_pos_fn, op, step=2, is_pos=True), opacity=sample_1d(e_norm_op, op, step=2), parent=100),
        mp.make_layer(7, "boca_risada", op, mp.shapes_mouth("risada"), anchor=(254, 348), opacity=sample_1d(m_laugh_op, op, step=2), parent=100),
        mp.make_layer(6, "boca_sorriso", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), opacity=sample_1d(m_smile_op, op, step=2), parent=100),
        mp.make_layer(5, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(4, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(3, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(12, "braco_esq_celular", op, arm_l_phone, anchor=(178, 326), opacity=sample_1d(phone_arm_op, op, step=2), parent=100),
        mp.make_layer(13, "braco_esq_neutro", op, arm_l_n, anchor=(178, 326), opacity=sample_1d(neutral_arm_l_op, op, step=2), parent=100),
        mp.make_layer(14, "braco_dir_neutro", op, arm_r_n, anchor=(328, 326), opacity=sample_1d(neutral_arm_r_op, op, step=2), parent=100),
        mp.make_layer(2, "perna_esq", op, leg_l_sh, anchor=(233, 395), parent=100),
        mp.make_layer(1, "perna_dir", op, leg_r_sh, anchor=(279, 395), parent=100),
        mp.make_layer(99, "sombra_chao", op, sh_shadow_grp, anchor=(256, 452), scale=shadow_sc),
        cactus_ctrl,
        root_ctrl,
    ]

    doc = mp.build_lottie_doc("kaktu_abraca_plantinhas", op, layers)
    assert doc["assets"] == []
    assert any(l.get("nm") == "flor" for l in doc["layers"])
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    kb = round(os.path.getsize(OUT_JSON) / 1024.0, 1)
    print(f"  [OK] lottie/interacoes/kaktu_abraca_plantinhas.json ({kb} KB)")
    return doc, skins_full, kb


def build_preview(doc, skins_full, kb):
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Estúdio Mandú — Abraça Amigos Plantinhas</title>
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
    <h1>🛍️ Mandú Abraça Amigos Plantinhas</h1>
    <p>Mandú dá 3 cliques no celularzinho ao lado do corpo (rosto 100% livre!), <strong>puuf!</strong> — surgem uma <strong>Espada-de-São-Jorge</strong> e um <strong>Ipê Amarelo</strong> pequenos no mesmo traço da Kaktu, e o Mandú passa os bracinhos por trás dando um abraço quentinho com coração subindo!</p>
    <div class="row">
      <span class="chip">kaktu_abraca_plantinhas.json</span>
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
  a.href = u; a.download = "kaktu_abraca_plantinhas.json"; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
}}
renderPills(); load();
</script></body></html>"""
    with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_abraca_plantinhas.html")


if __name__ == "__main__":
    print("=== ESTUDIO MANDU — GERANDO ABRACA AMIGOS PLANTINHAS ===")
    doc, skins, kb = build_abraca_plantinhas_studio()
    build_preview(doc, skins, kb)
    print("Pronto! Abra fabrica/preview_abraca_plantinhas.html no navegador.")
