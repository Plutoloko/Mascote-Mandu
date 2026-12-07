"""
Estudio Mandu — Animacao #4: Quem Le, Cresce! (kaktu_livro_crescimento.json)
Qualidade de estudio com fluidez organica e fidelidade 100% ao Mandu oficial:
  - Comeca SO o vasinho (sem cacto e sem flor), lendo concentrado um livrinho minimalista
  - 3 viradas fluidas de pagina com arco 3D (pagina levanta no meio da virada!)
  - A cada pagina virada, o cacto cresce por etapas saindo limpo de dentro da terra:
      1) Pagina 1 -> Broto fofo de cacto (cacto 100% reto e firme!)
      2) Pagina 2 -> Cacto cresce completo com os dois bracinhos e espinhos
      3) Pagina 3 -> Flor Mandacaru desabrocha no topo (camada 'flor' 100% modular!)
  - Recolhimento suave no final para loop infinito perfeito (6.0s = 180f @ 30fps, fundo transparente, zero cortes).
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

OUT_JSON = os.path.join(REPO_ROOT, "lottie", "cuidados", "kaktu_livro_crescimento.json")
PREVIEW_HTML = os.path.join(SCRIPT_DIR, "preview_livro_crescimento.html")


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
    if f <= 0.0: return 0.0
    if f >= 1.0: return 1.0
    if f < 0.62:
        return (1.0 + overshoot) * math.sin((f / 0.62) * math.pi * 0.5)
    q = (f - 0.62) / 0.38
    return (1.0 + overshoot) - overshoot * (q * q * (3.0 - 2.0 * q))


def build_cactus_separated():
    """Cacto oficial separado em tronco + braco esq + braco dir (com 16 espinhos) p/ crescer por etapas."""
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


def build_livro_crescimento_studio():
    op = 180  # 6.0s @ 30fps — ritmo fluido em 3 capitulos + fechamento suave!
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flor_orig = skins_full[0]["shapes"]

    sh_body, sh_left, sh_right = build_cactus_separated()
    leg_l_sh, leg_r_sh = mp.shapes_legs("neutro")

    # ==========================================================================
    # 1. CORPO & CACTO (100% reto e firme no vaso, micro-pulso a cada crescimento!)
    # ==========================================================================
    milestones = [38.0, 78.0, 116.0]

    def root_pos_fn(u):
        t = u * op
        breath = 2.0 * math.sin(2.0 * math.pi * u)
        lift = sum(3.2 * math.exp(-((t - m) / 7.5) ** 2) for m in milestones)
        return (256.0, 458.0 + breath - lift)

    def root_sc_fn(u):
        t = u * op
        breath = 1.1 * math.sin(2.0 * math.pi * u)
        pop = sum(2.0 * math.exp(-((t - m) / 7.0) ** 2) for m in milestones)
        return (88.0 - breath * 0.5 - pop * 0.4, 88.0 + breath + pop)

    root_ctrl = mp.make_null(
        100, "root_ctrl", op, anchor=(256, 456),
        pos=sample_vec(root_pos_fn, op, step=2, is_pos=True),
        scale=sample_vec(root_sc_fn, op, step=2, is_pos=False),
    )
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=0, parent=100)

    # ==========================================================================
    # 2. BRACOS & LIVRINHO MINIMALISTA NA BASE DO VASO (ZERO sobreposicao no rosto!)
    # ==========================================================================
    arm_l_book = [
        mp.shape_stroke(mp.path_from_cubics((178, 326), [((164, 356), (174, 384), (200, 390))], False), mp.C_INK, 6.0, nm="al"),
        mp.shape_fill(mp.ellipse_path(202, 390, 9.0, 7.5, 10), mp.C_INK, nm="hl"),
    ]
    arm_r_book = [
        mp.shape_stroke(mp.path_from_cubics((328, 326), [((342, 356), (332, 384), (308, 390))], False), mp.C_INK, 6.0, nm="ar"),
        mp.shape_fill(mp.ellipse_path(306, 390, 9.0, 7.5, -10), mp.C_INK, nm="hr"),
    ]

    # Flick sutil da mao direita ao virar cada uma das 3 paginas!
    flips = [(24.0, 38.0), (62.0, 76.0), (102.0, 116.0)]
    def arm_r_rot_fn(u):
        t = u * op
        ang = 0.0
        for t0, t1 in flips:
            tm = t0 - 2.0
            if tm <= t <= t0 + 10.0:
                ang -= 7.5 * math.sin(math.pi * ((t - tm) / 12.0))
        return ang

    # Livrinho aberto (y=368..412, bem abaixo dos olhos y=309..331 e boca y=338..351!)
    cov_l = mp.poly_path([(198, 372), (254, 379), (254, 412), (198, 405)], True)
    cov_r = mp.poly_path([(254, 379), (310, 372), (310, 405), (254, 412)], True)
    pg_l = mp.poly_path([(203, 368), (253, 375), (253, 407), (203, 400)], True)
    pg_r = mp.poly_path([(255, 375), (305, 368), (305, 400), (255, 407)], True)
    ribbon = mp.poly_path([(250, 406), (258, 406), (258, 420), (254, 416), (250, 420)], True)
    lines = [
        mp.poly_path([(211, 378), (244, 382)], False),
        mp.poly_path([(211, 386), (240, 390)], False),
        mp.poly_path([(211, 394), (243, 398)], False),
        mp.poly_path([(264, 382), (297, 378)], False),
        mp.poly_path([(264, 390), (294, 386)], False),
        mp.poly_path([(264, 398), (296, 394)], False),
    ]
    book_sh = [
        mp.shape_fill(ribbon, mp.C_POT, nm="rb"),
        mp.shape_stroke(ribbon, mp.C_INK, 2.4, nm="rbs"),
        mp.shape_fill(cov_l, mp.C_RIB, nm="cl"), mp.shape_stroke(cov_l, mp.C_INK, 3.6, nm="cls"),
        mp.shape_fill(cov_r, mp.C_RIB, nm="cr"), mp.shape_stroke(cov_r, mp.C_INK, 3.6, nm="crs"),
        mp.shape_fill(pg_l, "#FFFDF7", nm="pl"), mp.shape_stroke(pg_l, mp.C_INK, 2.6, nm="pls"),
        mp.shape_fill(pg_r, "#FFFDF7", nm="pr"), mp.shape_stroke(pg_r, mp.C_INK, 2.6, nm="prs"),
        *[mp.shape_stroke(ln, "#9BB0AD", 2.2, nm=f"ln{i}") for i, ln in enumerate(lines)],
    ]
    book_pos = sample_vec(lambda u: (254.0, 390.0 + 1.5 * math.sin(6.0 * math.pi * u)), op, step=3, is_pos=True)

    # Pagina que vira 3 vezes com ARCO 3D REAL (scaleX cos(pi*f), scaleY sobe +14% no meio!)
    flip_pg = mp.poly_path([(254, 375), (304, 368), (304, 400), (254, 407)], True)
    flip_sh = [
        mp.shape_fill(flip_pg, "#FFFDF7", nm="fp"),
        mp.shape_stroke(mp.poly_path([(264, 382), (296, 378)], False), "#9BB0AD", 2.0, nm="fl1"),
        mp.shape_stroke(mp.poly_path([(264, 390), (293, 386)], False), "#9BB0AD", 2.0, nm="fl2"),
        mp.shape_stroke(flip_pg, mp.C_INK, 2.6, nm="fps"),
    ]

    def flip_sc_fn(u):
        t = u * op
        for t0, t1 in flips:
            if t0 <= t <= t1:
                f = (t - t0) / (t1 - t0)
                fe = smoothstep(0.0, 1.0, f)
                c = math.cos(math.pi * fe)
                sx = (1.0 if c >= 0 else -1.0) * max(3.0, 100.0 * abs(c))
                sy = 100.0 + 14.0 * math.sin(math.pi * fe)
                return (sx, sy)
        return (100.0, 100.0)

    def flip_opa_fn(u):
        t = u * op
        for t0, t1 in flips:
            if t0 <= t <= t1:
                f = (t - t0) / (t1 - t0)
                if f < 0.12: return 100.0 * (f / 0.12)
                if f > 0.88: return 100.0 * ((1.0 - f) / 0.12)
                return 100.0
        return 0.0

    # ==========================================================================
    # 3. CRESCIMENTO DO CACTO POR ETAPAS (SINCRONIZADO COM AS 3 PAGINAS!)
    #    - 0..32f   : SO O VASO!
    #    - 32..48f  : Pagina 1 -> broto fofo (84% largura x 54% altura)
    #    - 70..86f  : Pagina 2 -> tronco completo (100x100%) + bracos esq/dir!
    #    - 110..124f: Pagina 3 -> flor Mandacaru desabrocha + brilhinhos!
    #    - 150..174f: Recolhimento reverso suave para fechar loop perfeito!
    # ==========================================================================
    def body_sc_fn(u):
        t = u * op
        if t < 32.0:
            return (25.0, 0.0)
        if t < 48.0:
            p = spring_pop((t - 32.0) / 16.0, overshoot=0.14)
            return (25.0 + 59.0 * p, 54.0 * p)
        if t < 70.0:
            return (84.0, 54.0)
        if t < 86.0:
            p = spring_pop((t - 70.0) / 16.0, overshoot=0.12)
            return (84.0 + 16.0 * p, 54.0 + 46.0 * p)
        if t < 158.0:
            return (100.0, 100.0)
        if t < 172.0:
            f = smoothstep(158.0, 172.0, t)
            return (100.0 - 75.0 * f, 100.0 * (1.0 - f))
        return (25.0, 0.0)

    def body_opa_fn(u):
        t = u * op
        if t < 32.0: return 0.0
        if t < 36.0: return 100.0 * ((t - 32.0) / 4.0)
        if t < 168.0: return 100.0
        if t < 173.0: return 100.0 * (1.0 - smoothstep(168.0, 173.0, t))
        return 0.0

    def arm_c_sc(t0, t1, t2, t3):
        def fn(u):
            t = u * op
            if t < t0: return (0.0, 0.0)
            if t < t1:
                s = 100.0 * spring_pop((t - t0) / (t1 - t0), overshoot=0.15)
                return (s, s)
            if t < t2: return (100.0, 100.0)
            if t < t3:
                s = 100.0 * (1.0 - smoothstep(t2, t3, t))
                return (s, s)
            return (0.0, 0.0)
        return sample_vec(fn, op, step=2, is_pos=False)

    left_sc = arm_c_sc(78.0, 90.0, 154.0, 164.0)
    right_sc = arm_c_sc(82.0, 94.0, 154.0, 164.0)
    flor_sc = arm_c_sc(110.0, 124.0, 150.0, 160.0)

    def flor_rot_fn(u):
        t = u * op
        if t < 110.0: return -24.0
        if t < 124.0:
            p = spring_pop((t - 110.0) / 14.0, overshoot=0.18)
            return -24.0 + 24.0 * p
        if t < 150.0:
            return 3.5 * math.sin(2.0 * math.pi * (t - 124.0) / 26.0)
        return -20.0 * smoothstep(150.0, 160.0, t)

    # 2 brilhinhos dourados comemorando o florescimento (118..140f)
    sparkle_layers = []
    for s_idx, (sx, sy, sr, dt) in enumerate([(348, 86, 10.5, 0), (356, 146, 8.0, 4)]):
        sh_sp = [mp.shape_fill(mp.star4_path(sx, sy, sr, sr * 0.34), mp.C_GOLD, nm=f"sp{s_idx}")]
        def sp_sc(u, _dt=dt):
            t = u * op
            t0 = 118.0 + _dt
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
    # 4. ROSTINHO FOFO ACIMA DO LIVRO (Olhos lendo atentos -> felizes ^ ^ no auge!)
    # ==========================================================================
    blush_l = mp.ellipse_path(208, 336, 9.5, 5.0)
    blush_r = mp.ellipse_path(300, 336, 9.5, 5.0)
    blushes = [mp.shape_fill(blush_l, mp.C_CORAL, 36, nm="bl"), mp.shape_fill(blush_r, mp.C_CORAL, 36, nm="br")]

    # Olhos posicionados 8px acima (y=320) p/ ficar 100% livre acima do livro (y=368..412)
    def eye_scan_pos(u):
        t = u * op
        # Movimentinho sutil lendo esquerda -> direita pelas linhas do livro!
        dx = 2.6 * math.sin(2.0 * math.pi * (t / 38.0))
        return (254.0 + dx, 320.0)

    def eye_blink_sc(u):
        t = u * op
        if 50.0 <= t <= 54.0 or 90.0 <= t <= 94.0:
            return (104.0, 12.0)
        return (100.0, 100.0)

    def e_happy_op(u):
        return 100.0 if 112.0 <= u * op <= 152.0 else 0.0
    def e_read_op(u):
        return 100.0 - e_happy_op(u)

    def m_laugh_op(u):
        return 100.0 if 112.0 <= u * op <= 142.0 else 0.0
    def m_smile_op(u):
        return 100.0 - m_laugh_op(u)

    layers = sparkle_layers + [
        mp.make_layer(15, "pagina_virando", op, flip_sh, anchor=(254, 390), scale=sample_vec(flip_sc_fn, op, step=2, is_pos=False), opacity=sample_1d(flip_opa_fn, op, step=2), parent=100),
        mp.make_layer(14, "livro", op, book_sh, anchor=(254, 390), pos=book_pos, parent=100),
        mp.make_layer(13, "braco_esq", op, arm_l_book, anchor=(178, 326), parent=100),
        mp.make_layer(12, "braco_dir", op, arm_r_book, anchor=(328, 326), rot=sample_1d(arm_r_rot_fn, op, step=2), parent=100),
        mp.make_layer(10, "flor", op, flor_orig, anchor=mp.DAISY_ANCHOR, scale=flor_sc, rot=sample_1d(flor_rot_fn, op, step=2), parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos_feliz", op, blushes + mp.shapes_eyes("feliz"), anchor=(254, 328), pos=[254, 320], opacity=sample_1d(e_happy_op, op, step=2), parent=100),
        mp.make_layer(8, "olhos_lendo", op, mp.shapes_eyes("normal"), anchor=(254, 328), pos=sample_vec(eye_scan_pos, op, step=2, is_pos=True), scale=sample_vec(eye_blink_sc, op, step=2, is_pos=False), opacity=sample_1d(e_read_op, op, step=2), parent=100),
        mp.make_layer(7, "boca_risada", op, mp.shapes_mouth("risada"), anchor=(254, 348), pos=[254, 342], opacity=sample_1d(m_laugh_op, op, step=2), parent=100),
        mp.make_layer(6, "boca_sorriso", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), pos=[254, 342], opacity=sample_1d(m_smile_op, op, step=2), parent=100),
        mp.make_layer(5, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(4, "cacto_braco_dir", op, sh_right, anchor=(296, 174), scale=right_sc, parent=101),
        mp.make_layer(3, "cacto_corpo", op, sh_body, anchor=(254, 250), scale=sample_vec(body_sc_fn, op, step=2, is_pos=False), opacity=sample_1d(body_opa_fn, op, step=2), parent=101),
        mp.make_layer(2, "cacto_braco_esq", op, sh_left, anchor=(190, 212), scale=left_sc, parent=101),
        mp.make_layer(1, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(11, "perna_esq", op, leg_l_sh, anchor=(233, 395), parent=100),
        mp.make_layer(16, "perna_dir", op, leg_r_sh, anchor=(279, 395), parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464)),
        cactus_ctrl,
        root_ctrl,
    ]

    doc = mp.build_lottie_doc("kaktu_livro_crescimento", op, layers)
    assert doc["assets"] == []
    assert any(l.get("nm") == "flor" for l in doc["layers"])
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    kb = round(os.path.getsize(OUT_JSON) / 1024.0, 1)
    print(f"  [OK] lottie/cuidados/kaktu_livro_crescimento.json ({kb} KB)")
    return doc, skins_full, kb


def build_preview(doc, skins_full, kb):
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Estúdio Mandú — Quem Lê, Cresce!</title>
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
    <h1>📖 Quem Lê, Cresce!</h1>
    <p>Começa <strong>só o vasinho</strong> lendo com o rosto bem livre acima do livro. A cada página virada em arco 3D suave, nascem por etapas: <strong>broto do cacto → cacto completo com bracinhos → flor Mandacaru</strong>!</p>
    <div class="row">
      <span class="chip">kaktu_livro_crescimento.json</span>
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
    <div style="margin-top:14px;font-size:12.5px;font-weight:700;">🌼 Testar Flor Modular ao Final da Leitura:</div>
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
  a.href = u; a.download = "kaktu_livro_crescimento.json"; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
}}
renderPills(); load();
</script></body></html>"""
    with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_livro_crescimento.html")


if __name__ == "__main__":
    print("=== ESTUDIO MANDU — GERANDO QUEM LE, CRESCE ===")
    doc, skins, kb = build_livro_crescimento_studio()
    build_preview(doc, skins, kb)
    print("Pronto! Abra fabrica/preview_livro_crescimento.html no navegador.")
