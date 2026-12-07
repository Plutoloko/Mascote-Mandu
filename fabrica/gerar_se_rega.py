"""
Estudio Mandu — Animacao #3: Mandu se Rega (kaktu_se_rega.json)
Qualidade de estudio com fluidez organica real e fidelidade 100% ao Mandu oficial:
  - Comeca SEM flor e com cacto 100% reto e firme dentro do vaso
  - Regadorzinho VERMELHO classico e bonito preso na mao do Mandu
  - Carinha super feliz de quem toma banho gostoso enquanto as gotinhas caem em arco
  - Flor Mandacaru nasce PETALA POR PETALA em sentido horario (2 camadas = zero riscos cruzados!)
  - As petalas NAO se desmancham: ficam intactas balancando felizes e recolhem juntas suavemente p/ loop
  - Loop infinito perfeito (6.0s = 180f @ 30fps), fundo 100% transparente, 512x512, zero cortes!
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

OUT_JSON = os.path.join(REPO_ROOT, "lottie", "cuidados", "kaktu_se_rega.json")
PREVIEW_HTML = os.path.join(SCRIPT_DIR, "preview_se_rega.html")


# ==============================================================================
# CURVAS HARMONICAS CONTINUAS (ZERO DEGRAUS ROBOTICOS)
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
    """Curva elastica suave para f in [0, 1]: 0 -> 1+overshoot -> 1."""
    if f <= 0.0:
        return 0.0
    if f >= 1.0:
        return 1.0
    if f < 0.62:
        q = f / 0.62
        return (1.0 + overshoot) * math.sin(q * math.pi * 0.5)
    q = (f - 0.62) / 0.38
    return (1.0 + overshoot) - overshoot * (q * q * (3.0 - 2.0 * q))


def arm_rot_deg(t):
    """Braco direito erguido regando (0..50f), desce relaxado (50..62f) e sobe suave p/ loop (164..180f)."""
    if t <= 12.0:
        return 10.0
    elif t <= 22.0:
        return 10.0 - 20.0 * smoothstep(12.0, 22.0, t)
    elif t <= 48.0:
        u = (t - 22.0) / 26.0
        return -10.0 - 2.2 * math.sin(2.0 * math.pi * u)
    elif t <= 62.0:
        return -10.0 + 88.0 * smoothstep(48.0, 62.0, t)
    elif t <= 164.0:
        u = (t - 62.0) / 102.0
        return 78.0 + 2.5 * math.sin(2.0 * math.pi * u)
    else:
        return 78.0 - 68.0 * smoothstep(164.0, 180.0, t)


def build_se_rega_studio():
    op = 180  # 6.0s @ 30fps — fluido e loop infinito perfeito!

    leg_l_sh, leg_r_sh = mp.shapes_legs("neutro")
    arm_l_hip, _ = mp.shapes_arms("aceno")

    # ==========================================================================
    # 1. CORPO & CACTO (100% fiel ao Mandu oficial — cacto reto e firme!)
    # ==========================================================================
    def root_pos_fn(u):
        t = u * op
        breath = 2.0 * math.sin(2.0 * math.pi * u)
        # Pulinho gostoso curtindo o banho (18..54) + leve erguida feliz ao nascer a flor (88)
        shower_bob = 3.2 * abs(math.sin(2.0 * math.pi * (t - 18.0) / 18.0)) if 18.0 <= t <= 54.0 else 0.0
        bloom_lift = 3.5 * math.exp(-((t - 88.0) / 10.0) ** 2)
        return (240.0, 458.0 + breath - shower_bob - bloom_lift)

    def root_sc_fn(u):
        t = u * op
        breath = 1.2 * math.sin(2.0 * math.pi * u)
        bloom_pop = 2.2 * math.exp(-((t - 88.0) / 9.0) ** 2)
        return (86.0 - breath * 0.5 - bloom_pop * 0.4, 86.0 + breath + bloom_pop)

    def root_rot_fn(u):
        t = u * op
        # Balanco suave e feliz de quem toma um banho gostoso (16..56)!
        if 16.0 <= t <= 56.0:
            f = (t - 16.0) / 40.0
            return 3.4 * math.sin(2.0 * math.pi * f) * math.sin(math.pi * f)
        return 0.0

    root_ctrl = mp.make_null(
        100, "root_ctrl", op, anchor=(256, 456),
        pos=sample_vec(root_pos_fn, op, step=2, is_pos=True),
        scale=sample_vec(root_sc_fn, op, step=2, is_pos=False),
        rot=sample_1d(root_rot_fn, op, step=2),
    )
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=0, parent=100)

    # ==========================================================================
    # 2. BRACO DIREITO + REGADOR FOFO VERMELHO (IGUAL A REFERENCIA!)
    # ==========================================================================
    arm_r_sh = [
        mp.shape_stroke(mp.path_from_cubics((328, 326), [((358, 324), (388, 302), (402, 266))], False), mp.C_INK, 6.0, nm="ar"),
        mp.shape_fill(mp.ellipse_path(406, 256, 10.0, 13.0, 16), mp.C_INK, nm="hrp"),
        mp.shape_fill(mp.ellipse_path(396, 258, 4.8, 7.8, -26), mp.C_INK, nm="hrt"),
    ]
    arm_r_ctrl = mp.make_null(
        102, "arm_r_ctrl", op, anchor=(328, 326),
        rot=sample_1d(lambda u: arm_rot_deg(u * op), op, step=2),
        parent=100,
    )

    # Silhueta exata da imagem de referencia, agora VERMELHA vibrante (#E63946) e sem carinha no regador!
    C_RED = "#E63946"
    C_RED_SH = "#C11F2D"
    C_RED_IN = "#9B1623"
    C_RED_ROSE = "#F26470"

    # Alca generosa em D a direita, segurada pela maozinha do Mandu
    can_d_handle = mp.path_from_cubics((398, 218), [
        ((426, 214), (428, 254), (404, 258)),
    ], False)

    # Bico reto afunilado apontando pra esquerda/cima + cone do crivo vermelho com furinhos
    can_spout = mp.poly_path([(366, 238), (347, 210), (344, 216), (368, 254)], True)
    can_spout_sh = mp.poly_path([(366, 246), (345, 213), (344, 216), (368, 254)], True)
    can_cone = mp.poly_path([(347, 210), (336, 198), (330, 222), (344, 216)], True)
    can_rose_face = mp.ellipse_path(333, 210, 3.8, 12.5, rot_deg=15)
    rose_dots = [
        mp.ellipse_path(335.5, 202.0, 1.3, 1.3),
        mp.ellipse_path(334.0, 207.5, 1.3, 1.3),
        mp.ellipse_path(332.5, 213.0, 1.3, 1.3),
        mp.ellipse_path(331.0, 218.5, 1.3, 1.3),
    ]

    # Corpo trapezio gordinho levemente inclinado pra esquerda, com abertura oval + detalhe de tampa + brilho branco!
    can_body = mp.path_from_cubics((366, 218), [
        ((376, 210), (390, 208), (398, 212)),
        ((406, 228), (410, 246), (406, 258)),
        ((400, 267), (374, 268), (367, 258)),
        ((363, 244), (363, 228), (366, 218)),
    ], True)
    can_sh_path = mp.path_from_cubics((392, 211), [
        ((395, 211), (397, 211), (398, 212)),
        ((406, 228), (410, 246), (406, 258)),
        ((401, 266), (382, 267), (374, 262)),
        ((392, 254), (396, 234), (392, 211)),
    ], True)
    can_top_open = mp.ellipse_path(382, 214, 16.5, 5.0, rot_deg=-14)
    can_top_lid = mp.path_from_cubics((366, 218), [
        ((373, 212), (380, 210), (384, 214)),
        ((379, 219), (371, 220), (366, 218)),
    ], True)
    can_shine_line = mp.poly_path([(370, 226), (372, 245)], False)
    can_shine_dot1 = mp.ellipse_path(373, 251, 1.8, 1.8)
    can_shine_dot2 = mp.ellipse_path(374, 256, 1.5, 1.5)

    can_sh = [
        # Alca em D dupla (borda preta + vermelho por cima)
        mp.shape_stroke(can_d_handle, mp.C_INK, 11.0, nm="hdo"),
        mp.shape_stroke(can_d_handle, C_RED, 5.4, nm="hdf"),
        # Bico afunilado + cone do crivo vermelho com furinhos
        mp.shape_fill(can_spout, C_RED, nm="sp"),
        mp.shape_fill(can_spout_sh, C_RED_SH, nm="spsh"),
        mp.shape_stroke(can_spout, mp.C_INK, 4.0, nm="sps"),
        mp.shape_fill(can_cone, C_RED, nm="cn"),
        mp.shape_stroke(can_cone, mp.C_INK, 4.0, nm="cns"),
        mp.shape_fill(can_rose_face, C_RED_ROSE, nm="rz"),
        mp.shape_stroke(can_rose_face, mp.C_INK, 3.6, nm="rzs"),
        *[mp.shape_fill(rd, mp.C_INK, nm=f"rd{i}") for i, rd in enumerate(rose_dots)],
        # Corpo vermelho + sombra + abertura oval superior + meia-lua + brilho branco (risco + 2 pontinhos)
        mp.shape_fill(can_body, C_RED, nm="bd"),
        mp.shape_fill(can_sh_path, C_RED_SH, nm="bdsh"),
        mp.shape_fill(can_top_open, C_RED_IN, nm="btop"),
        mp.shape_fill(can_top_lid, C_RED, nm="blid"),
        mp.shape_stroke(can_top_lid, mp.C_INK, 2.8, nm="blids"),
        mp.shape_stroke(can_top_open, mp.C_INK, 3.6, nm="btops"),
        mp.shape_stroke(can_shine_line, mp.C_WHITE, 3.2, nm="shl"),
        mp.shape_fill(can_shine_dot1, mp.C_WHITE, nm="shd1"),
        mp.shape_fill(can_shine_dot2, mp.C_WHITE, nm="shd2"),
        mp.shape_stroke(can_body, mp.C_INK, 4.2, nm="bds"),
    ]

    def can_scale_fn(u):
        t = u * op
        if t < 12.0:
            s = 100.0 * spring_pop(t / 12.0, overshoot=0.14)
            return (s, s)
        if t <= 50.0:
            return (100.0, 100.0)
        if t < 60.0:
            s = 100.0 * (1.0 - smoothstep(50.0, 60.0, t))
            return (s, s)
        return (0.0, 0.0)

    def can_opa_fn(u):
        t = u * op
        if t < 4.0:
            return 100.0 * (t / 4.0)
        if t <= 54.0:
            return 100.0
        if t < 60.0:
            return 100.0 * (1.0 - smoothstep(54.0, 60.0, t))
        return 0.0

    # ==========================================================================
    # 3. 5 GOTINHAS AZUIS EM ARCO PARABOLICO SAINDO DO CRIVO VERMELHO
    # ==========================================================================
    spout_start = (312.0, 208.0)
    flower_target = mp.DAISY_ANCHOR  # (300.0, 121.0)
    drop_layers = []
    for d_idx, t0 in enumerate([18, 24, 30, 36, 42]):
        dur = 16
        spread_x = (d_idx % 3 - 1) * 5.0
        d_shape = mp.path_from_cubics((0, -6.5), [((4.5, -0.5), (5.2, 4.2), (0, 6.5)), ((-5.2, 4.2), (-4.5, -0.5), (0, -6.5))], True)
        sh_d = [mp.shape_fill(d_shape, mp.C_WATER, nm="df"), mp.shape_stroke(d_shape, mp.C_INK, 2.0, nm="ds")]

        def d_pos_fn(u, _t0=t0, _dur=dur, _sx=spread_x):
            dt = u * op - _t0
            if 0.0 <= dt <= _dur:
                f = dt / float(_dur)
                x0, y0 = spout_start
                x1, y1 = (flower_target[0] + _sx, flower_target[1] + 6.0)
                x = x0 + (x1 - x0) * f
                y_lin = y0 + (y1 - y0) * f
                arc = 4.0 * f * (1.0 - f)
                return (x, y_lin - 68.0 * arc)
            return spout_start

        def d_opa_fn(u, _t0=t0, _dur=dur):
            dt = u * op - _t0
            if 0.0 <= dt <= _dur:
                f = dt / float(_dur)
                if f < 0.15: return 100.0 * (f / 0.15)
                if f > 0.78: return 100.0 * ((1.0 - f) / 0.22)
                return 100.0
            return 0.0

        def d_rot_fn(u, _t0=t0, _dur=dur):
            dt = u * op - _t0
            if 0.0 <= dt <= _dur:
                return -22.0 + 44.0 * (dt / float(_dur))
            return 0.0

        drop_layers.append(mp.make_layer(
            40 + d_idx, f"gota_{d_idx}", op, sh_d, anchor=(0, 0),
            pos=sample_vec(d_pos_fn, op, step=2, is_pos=True),
            rot=sample_1d(d_rot_fn, op, step=2),
            opacity=sample_1d(d_opa_fn, op, step=2),
            parent=100,
        ))

    # ==========================================================================
    # 4. FLOR MANDACARU: NASCE PETALA POR PETALA E FICA INTACTA (NAO SE DESMANCHA!)
    # ==========================================================================
    cx, cy = mp.DAISY_ANCHOR
    n_petals = 10
    start_deg = -96.0

    # Controlador do conjunto inteiro da flor para balancar feliz e recolher JUNTAS no fim do loop!
    def fg_rot_fn(u):
        t = u * op
        if 86.0 <= t <= 164.0:
            return 4.2 * math.sin(4.0 * math.pi * (t - 86.0) / 78.0)
        return 0.0

    def fg_sc_fn(u):
        t = u * op
        if t < 152.0:
            return (100.0, 100.0)
        if t < 168.0:
            s = 100.0 * (1.0 - smoothstep(152.0, 168.0, t))
            return (s, s)
        return (0.0, 0.0)

    def fg_opa_fn(u):
        t = u * op
        if t < 158.0:
            return 100.0
        if t < 168.0:
            return 100.0 * (1.0 - smoothstep(158.0, 168.0, t))
        return 0.0

    flor_group_ctrl = mp.make_null(
        103, "flor_group_ctrl", op, anchor=(cx, cy),
        rot=sample_1d(fg_rot_fn, op, step=2),
        scale=sample_vec(fg_sc_fn, op, step=2, is_pos=False),
        parent=101,
    )

    petal_out_layers = []
    petal_fill_layers = []

    for k in range(n_petals):
        ang = start_deg + k * (360.0 / n_petals)
        rad = math.radians(ang)
        pcx = cx + math.cos(rad) * 25.8
        pcy = cy + math.sin(rad) * 25.8
        ep = mp.ellipse_path(pcx, pcy, 18.2, 8.9, rot_deg=ang)

        t_bloom = 56.0 + k * 2.4  # t=56 .. 77.6 (nasce uma por uma em sentido horario!)

        def make_p_sc(u, _tb=t_bloom):
            t = u * op
            if t < _tb:
                return (0.0, 0.0)
            if t < _tb + 10.0:
                s = 100.0 * spring_pop((t - _tb) / 10.0, overshoot=0.16)
                return (s, s)
            if t < 170.0:
                return (100.0, 100.0)
            return (0.0, 0.0)

        def make_p_opa(u, _tb=t_bloom):
            t = u * op
            if t < _tb:
                return 0.0
            if t < _tb + 2.5:
                return 100.0 * ((t - _tb) / 2.5)
            if t < 158.0:
                return 100.0
            if t < 168.0:
                return 100.0 * (1.0 - smoothstep(158.0, 168.0, t))
            return 0.0

        p_sc = sample_vec(make_p_sc, op, step=2, is_pos=False)
        p_opa = sample_1d(make_p_opa, op, step=2)

        petal_out_layers.append(mp.make_layer(
            70 + k, f"petala_out_{k}", op, [mp.shape_stroke(ep, mp.C_INK, 6.2, nm="po")],
            anchor=(cx, cy), scale=p_sc, opacity=p_opa, parent=103,
        ))
        petal_fill_layers.append(mp.make_layer(
            50 + k, f"petala_fill_{k}", op, [mp.shape_fill(ep, mp.C_WHITE, nm="pf")],
            anchor=(cx, cy), scale=p_sc, opacity=p_opa, parent=103,
        ))

    # Miolo estrelado dourado #FDAD0C nasce logo apos as 10 petalas (t=80..92) e fica intacto com a flor!
    s_pts = []
    for k in range(20):
        ang = math.radians(start_deg + k * 18.0)
        r = 25.2 if k % 2 == 0 else 16.6
        s_pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    star_sh = [mp.shape_fill(mp.poly_path(s_pts, True), mp.C_GOLD, nm="star")]

    def star_sc_fn(u):
        t = u * op
        if t < 80.0:
            return (0.0, 0.0)
        if t < 92.0:
            s = 100.0 * spring_pop((t - 80.0) / 12.0, overshoot=0.16)
            return (s, s)
        if t < 170.0:
            return (100.0, 100.0)
        return (0.0, 0.0)

    def star_opa_fn(u):
        t = u * op
        if t < 80.0:
            return 0.0
        if t < 84.0:
            return 100.0 * ((t - 80.0) / 4.0)
        if t < 158.0:
            return 100.0
        if t < 168.0:
            return 100.0 * (1.0 - smoothstep(158.0, 168.0, t))
        return 0.0

    star_layer = mp.make_layer(
        65, "flor_miolo", op, star_sh, anchor=(cx, cy),
        scale=sample_vec(star_sc_fn, op, step=2, is_pos=False),
        opacity=sample_1d(star_opa_fn, op, step=2),
        parent=103,
    )

    # 2 brilhinhos dourados sutis comemorando o desabrochar completo (t=88..110)
    sparkle_layers = []
    for s_idx, (sx, sy, sr, dt) in enumerate([(348, 86, 10.5, 0), (356, 146, 8.0, 4)]):
        sh_sp = [mp.shape_fill(mp.star4_path(sx, sy, sr, sr * 0.34), mp.C_GOLD, nm=f"sp{s_idx}")]
        def sp_sc(u, _dt=dt):
            t = u * op
            t0 = 88.0 + _dt
            if t0 <= t <= t0 + 20.0:
                s = 110.0 * math.sin(math.pi * ((t - t0) / 20.0))
                return (s, s)
            return (0.0, 0.0)
        sparkle_layers.append(mp.make_layer(
            30 + s_idx, f"brilho_flor_{s_idx}", op, sh_sp, anchor=(sx, sy),
            scale=sample_vec(sp_sc, op, step=2, is_pos=False),
            parent=101,
        ))

    # ==========================================================================
    # 5. ROSTINHO EXPRESSIVO NO VASO — CARINHA DE BANHO FELIZ!
    #    - 16..56f: carinha de "banho gostoso!" (olhos ^ ^ bem fechadinhos, sobrancelhas relaxadas, bochechas + risada aberta!)
    #    - 86..152f: olhinhos felizes ^ ^ admirando a flor intacta
    #    - restante: olhinhos fofos normais + sorriso sereno (com piscadinha em t=164)
    # ==========================================================================
    blush_l = mp.ellipse_path(206, 344, 10.5, 5.6)
    blush_r = mp.ellipse_path(302, 344, 10.5, 5.6)
    blushes = [mp.shape_fill(blush_l, mp.C_CORAL, 40, nm="bl"), mp.shape_fill(blush_r, mp.C_CORAL, 40, nm="br")]
    brow_l = mp.path_from_cubics((216, 311), [((222, 306), (230, 306), (236, 311))], False)
    brow_r = mp.path_from_cubics((272, 311), [((278, 306), (286, 306), (292, 311))], False)
    brows = [mp.shape_stroke(brow_l, mp.C_INK, 3.2, nm="brl"), mp.shape_stroke(brow_r, mp.C_INK, 3.2, nm="brr")]

    def e_shower_op(u):
        return 100.0 if 16.0 <= u * op <= 56.0 else 0.0
    def e_admire_op(u):
        return 100.0 if 86.0 <= u * op <= 150.0 else 0.0
    def e_norm_op(u):
        t = u * op
        return 0.0 if (16.0 <= t <= 56.0 or 86.0 <= t <= 150.0) else 100.0

    e_norm_sc = sample_vec(lambda u: (104.0, 12.0) if 164.0 <= u * op <= 168.0 else (100.0, 100.0), op, step=2, is_pos=False)

    # Boca: risada aberta feliz no banho (16..56) e no auge (86..126), sorriso fofo no resto
    def m_laugh_op(u):
        t = u * op
        return 100.0 if (16.0 <= t <= 56.0 or 86.0 <= t <= 126.0) else 0.0
    def m_smile_op(u):
        return 100.0 - m_laugh_op(u)

    layers = drop_layers + sparkle_layers + [
        star_layer,
    ] + petal_fill_layers + petal_out_layers + [
        mp.make_layer(25, "regador", op, can_sh, anchor=(406, 256), scale=sample_vec(can_scale_fn, op, step=2, is_pos=False), opacity=sample_1d(can_opa_fn, op, step=2), parent=102),
        mp.make_layer(19, "olhos_banho", op, blushes + brows + mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=sample_1d(e_shower_op, op, step=2), parent=100),
        mp.make_layer(9, "olhos_admirar", op, blushes + mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=sample_1d(e_admire_op, op, step=2), parent=100),
        mp.make_layer(8, "olhos_normal", op, mp.shapes_eyes("normal"), anchor=(254, 328), scale=e_norm_sc, opacity=sample_1d(e_norm_op, op, step=2), parent=100),
        mp.make_layer(7, "boca_risada", op, mp.shapes_mouth("risada"), anchor=(254, 348), opacity=sample_1d(m_laugh_op, op, step=2), parent=100),
        mp.make_layer(6, "boca_sorriso", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), opacity=sample_1d(m_smile_op, op, step=2), parent=100),
        mp.make_layer(5, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(4, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(3, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(12, "braco_esq", op, arm_l_hip, anchor=(178, 326), parent=100),
        mp.make_layer(13, "braco_dir", op, arm_r_sh, anchor=(328, 326), parent=102),
        mp.make_layer(2, "perna_esq", op, leg_l_sh, anchor=(233, 395), parent=100),
        mp.make_layer(1, "perna_dir", op, leg_r_sh, anchor=(279, 395), parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464), pos=[240, 464]),
        flor_group_ctrl,
        arm_r_ctrl,
        cactus_ctrl,
        root_ctrl,
    ]

    doc = mp.build_lottie_doc("kaktu_se_rega", op, layers)
    assert doc["assets"] == []
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    kb = round(os.path.getsize(OUT_JSON) / 1024.0, 1)
    print(f"  [OK] lottie/cuidados/kaktu_se_rega.json ({kb} KB)")
    return doc, kb


def build_preview(doc, kb):
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Estúdio Mandú — Mandú se Rega (Revisado)</title>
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
  button.primary{{background:#0E5C53;color:#fff;border-color:#0E5C53;}}
  .chip{{font-size:12px;font-weight:700;background:#EBF3F1;color:#0E5C53;padding:4px 10px;border-radius:8px;}}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
</head><body><div class="wrap">
<div class="card">
  <div class="stage" id="st"><div id="anim"></div></div>
  <div>
    <h1>🚿 Mandú se Rega</h1>
    <p>Mandú segura um <strong>regadorzinho clássico vermelho</strong>, faz aquela <strong>carinha de banho feliz</strong> curtindo a água e faz a flor Mandacaru nascer <strong>pétala por pétala</strong> (sem se desmanchar!) — depois a flor inteira balança contente e recolhe juntinha para fechar o loop infinito.</p>
    <div class="row">
      <span class="chip">kaktu_se_rega.json</span>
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
  </div>
</div>
</div>
<script>
const RAW = {json.dumps(doc, separators=(",", ":"))};
let anim = null, bg = 0, spI = 1, playing = true;
const bgs = ["", "check", "dark"], bgL = ["🎨 Fundo: Branco", "🏁 Fundo: Transparente", "🌙 Fundo: Escuro"], sps = [0.5, 1.0, 1.5];

anim = lottie.loadAnimation({{ container: document.getElementById("anim"), renderer: "svg", loop: true, autoplay: true, animationData: RAW }});
function cycleBg() {{ bg = (bg + 1) % 3; document.getElementById("bgBtn").textContent = bgL[bg]; document.getElementById("st").className = "stage " + bgs[bg]; }}
function cycleSp() {{ spI = (spI + 1) % 3; anim.setSpeed(sps[spI]); document.getElementById("spBtn").textContent = "⚡ " + sps[spI] + "x"; }}
function togglePlay() {{ playing = !playing; playing ? anim.play() : anim.pause(); document.getElementById("ppBtn").textContent = playing ? "⏸ Pausar" : "▶ Reproduzir"; }}
function dl() {{
  const blob = new Blob([JSON.stringify(RAW)], {{type:"application/json"}});
  const u = URL.createObjectURL(blob); const a = document.createElement("a");
  a.href = u; a.download = "kaktu_se_rega.json"; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
}}
</script></body></html>"""
    with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_se_rega.html")


if __name__ == "__main__":
    print("=== ESTUDIO MANDU — GERANDO MANDU SE REGA (REVISADO) ===")
    doc, kb = build_se_rega_studio()
    build_preview(doc, kb)
    print("Pronto! Abra fabrica/preview_se_rega.html no navegador.")
