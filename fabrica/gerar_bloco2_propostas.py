"""
Bloco 2 — Todas as 6 Novas Propostas de Animacao do Mandu (Briefing Marco & Julia)
100% Python stdlib, 100% vetorial ("assets": []), fundo transparente, 512x512 @ 30fps,
loop infinito perfeito e zero cortes nas laterais!

Gera:
  1. lottie/cuidados/kaktu_livro_crescimento.json     (Vaso lendo livro -> cacto cresce a cada pagina)
  2. lottie/luminosidade/kaktu_chuva_guardachuva.json (Andando -> flor brota -> guarda-chuva -> chuva)
  3. lottie/cuidados/kaktu_se_rega.json               (Sem flor -> rega -> petala por petala -> petalas caem)
  4. lottie/interacoes/kaktu_abraca_plantinhas.json   (Celular -> puuf -> 2 plantinhas -> abraco!)
  5. lottie/luminosidade/kaktu_vento_forte.json       (Vento forte: ZERO linhas de vento, flor palmeira!)
  6. lottie/luminosidade/kaktu_chuva_poca.json        (Chuva: 1 elemento poca d'agua + pulinhos + mini splash!)
  +  fabrica/preview_propostas.html                   (Leitor interativo com todas as 6 ao vivo!)
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

PREVIEW_OUT = os.path.join(SCRIPT_DIR, "preview_propostas.html")


# ==============================================================================
# HELPERS REUTILIZAVEIS (Cacto em 3 partes + Spring + Petalas individuais)
# ==============================================================================
def spring_kf(t0, t1, t2, t3, op, over=1.45, s_end=100):
    kfs = []
    if t0 > 0:
        kfs.append({"t": 0, "s": [0, 0, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.667, 0.667, 0.667], "y": [1, 1, 1]}})
    kfs.extend([
        {"t": t0, "s": [0, 0, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.37, 0.37, 0.67], "y": [over, over, 1]}},
        {"t": t1, "s": [s_end, s_end, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.667, 0.667, 0.667], "y": [1, 1, 1]}},
        {"t": t2, "s": [s_end, s_end, 100], "o": {"x": [0.55, 0.55, 0.55], "y": [0, 0, 0]}, "i": {"x": [0.85, 0.85, 0.85], "y": [1, 1, 1]}},
        {"t": t3, "s": [0, 0, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.667, 0.667, 0.667], "y": [1, 1, 1]}},
    ])
    if t3 < op:
        kfs.append({"t": op, "s": [0, 0, 100]})
    else:
        kfs[-1] = {"t": op, "s": [0, 0, 100]}
    return {"a": 1, "k": kfs}


def shapes_cactus_parts():
    """Retorna (sh_body, sh_left, sh_right) separados com seus espinhos p/ brotar em sequencia."""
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


def save_lottie(rel_path, doc):
    full = os.path.join(REPO_ROOT, rel_path.replace("/", os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    assert doc["assets"] == []
    with open(full, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    kb = round(os.path.getsize(full) / 1024.0, 1)
    print(f"  [OK] {rel_path:46s} {kb:5.1f} KB")
    return full, kb


# ==============================================================================
# 1. QUEM LE, CRESCE! (Vaso lendo livro -> a cada pagina virada o cacto cresce!)
# ==============================================================================
def build_livro_crescimento(flor_shapes):
    op = 135  # 4.5s @ 30fps, loop infinito!
    sh_body, sh_left, sh_right = shapes_cactus_parts()
    leg_l, leg_r = mp.shapes_legs("neutro")

    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(256, 456), pos=[256, 460], scale=mp.kf_vec([
        (0, [94, 94]), (30, [95, 92]), (60, [93, 95]), (95, [95, 93]), (135, [94, 94]),
    ]))
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=mp.kf_1d([(0, 0), (68, 1.5), (100, -1.5), (135, 0)]), parent=100)

    # Bracinhos segurando o livrinho aberto na frente do vaso (nao cobre os olhos!)
    arm_l = [
        mp.shape_stroke(mp.path_from_cubics((178, 326), [((166, 356), (178, 382), (206, 386))], False), mp.C_INK, 6.0, nm="al"),
        mp.shape_fill(mp.ellipse_path(209, 386, 8.5, 7.0, 8), mp.C_INK, nm="hl"),
    ]
    arm_r = [
        mp.shape_stroke(mp.path_from_cubics((328, 326), [((340, 356), (328, 382), (300, 386))], False), mp.C_INK, 6.0, nm="ar"),
        mp.shape_fill(mp.ellipse_path(297, 386, 8.5, 7.0, -8), mp.C_INK, nm="hr"),
    ]

    # Livrinho aberto minimalista (capa verde Kaktu #0E5C53, paginas creme #FFF9EE)
    cov_l = mp.poly_path([(202, 368), (254, 376), (254, 412), (202, 404)], True)
    cov_r = mp.poly_path([(254, 376), (306, 368), (306, 404), (254, 412)], True)
    pg_l = mp.poly_path([(207, 364), (253, 372), (253, 406), (207, 398)], True)
    pg_r = mp.poly_path([(255, 372), (301, 364), (301, 398), (255, 406)], True)
    ln1 = mp.poly_path([(214, 374), (244, 379)], False)
    ln2 = mp.poly_path([(214, 383), (240, 388)], False)
    ln3 = mp.poly_path([(264, 379), (294, 374)], False)
    ln4 = mp.poly_path([(264, 388), (290, 383)], False)
    book_sh = [
        mp.shape_fill(cov_l, mp.C_RIB, nm="cl"), mp.shape_stroke(cov_l, mp.C_INK, 3.6, nm="cls"),
        mp.shape_fill(cov_r, mp.C_RIB, nm="cr"), mp.shape_stroke(cov_r, mp.C_INK, 3.6, nm="crs"),
        mp.shape_fill(pg_l, "#FFFDF7", nm="pl"), mp.shape_stroke(pg_l, mp.C_INK, 2.8, nm="pls"),
        mp.shape_fill(pg_r, "#FFFDF7", nm="pr"), mp.shape_stroke(pg_r, mp.C_INK, 2.8, nm="prs"),
        mp.shape_stroke(ln1, "#9BB0AD", 2.2, nm="l1"), mp.shape_stroke(ln2, "#9BB0AD", 2.2, nm="l2"),
        mp.shape_stroke(ln3, "#9BB0AD", 2.2, nm="l3"), mp.shape_stroke(ln4, "#9BB0AD", 2.2, nm="l4"),
    ]
    book_pos = mp.kf_vec([(0, [254, 386]), (24, [254, 383]), (54, [254, 383]), (82, [254, 383]), (135, [254, 386])], is_pos=True)

    # Pagina que vira 3 vezes (t=18..28, t=48..58, t=76..86) usando scaleX 100 -> -100 ancorada na lombada (254, 388)!
    flip_pg = mp.poly_path([(254, 372), (300, 364), (300, 398), (254, 406)], True)
    flip_sh = [mp.shape_fill(flip_pg, "#FFFDF7", nm="fp"), mp.shape_stroke(flip_pg, mp.C_INK, 2.6, nm="fps")]
    flip_sx = mp.kf_vec([
        (0, [100, 100]), (18, [100, 100]), (23, [8, 108]), (28, [-100, 100]), (29, [100, 100]),
        (48, [100, 100]), (53, [8, 108]), (58, [-100, 100]), (59, [100, 100]),
        (76, [100, 100]), (81, [8, 108]), (86, [-100, 100]), (87, [100, 100]), (135, [100, 100]),
    ])
    flip_op = mp.kf_1d([
        (0, 0), (17, 0), (18, 100), (28, 100), (29, 0),
        (47, 0), (48, 100), (58, 100), (59, 0),
        (75, 0), (76, 100), (86, 100), (87, 0), (135, 0),
    ])

    # Cacto cresce a cada virada de pagina!
    # Pagina 1 (t=24) -> tronco brota da terra!
    body_sc = spring_kf(24, 40, 118, 130, op, over=1.55)
    # Pagina 2 (t=54) -> bracinhos brotam!
    left_sc = spring_kf(54, 67, 115, 125, op, over=1.45)
    right_sc = spring_kf(58, 71, 114, 124, op, over=1.45)
    # Pagina 3 (t=82) -> flor desabrocha!
    flor_sc = spring_kf(82, 95, 112, 121, op, over=1.50)

    # Olhos normais lendo (0..82) -> olhos felizes (^ ^) quando a flor nasce (82..116) -> normal de novo!
    eyes_read_op = mp.kf_1d([(0, 100), (81, 100), (83, 0), (116, 0), (118, 100), (135, 100)])
    eyes_happy_op = mp.kf_1d([(0, 0), (81, 0), (83, 100), (116, 100), (118, 0), (135, 0)])
    eye_shift = mp.kf_vec([(0, [252, 326]), (20, [257, 326]), (45, [252, 326]), (70, [257, 326]), (135, [252, 326])], is_pos=True)

    # Brilhozinho ao nascer a flor
    sp_sc = spring_kf(88, 98, 106, 114, op, over=1.35)
    sp_layer = mp.make_layer(20, "brilho_saber", op, [mp.shape_fill(mp.star4_path(344, 86, 11.0, 3.6), mp.C_GOLD, nm="s")], anchor=(344, 86), scale=sp_sc, parent=101)

    layers = [
        sp_layer,
        mp.make_layer(15, "pagina_virando", op, flip_sh, anchor=(254, 388), scale=flip_sx, opacity=flip_op, parent=100),
        mp.make_layer(14, "livro", op, book_sh, anchor=(254, 386), pos=book_pos, parent=100),
        mp.make_layer(13, "braco_esq", op, arm_l, anchor=(178, 326), parent=100),
        mp.make_layer(12, "braco_dir", op, arm_r, anchor=(328, 326), parent=100),
        mp.make_layer(10, "flor", op, flor_shapes, anchor=mp.DAISY_ANCHOR, scale=flor_sc, parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos_feliz", op, mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=eyes_happy_op, parent=100),
        mp.make_layer(8, "olhos_lendo", op, mp.shapes_eyes("normal"), anchor=(254, 328), pos=eye_shift, opacity=eyes_read_op, parent=100),
        mp.make_layer(7, "boca", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), parent=100),
        mp.make_layer(6, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(5, "cacto_braco_dir", op, sh_right, anchor=(296, 174), scale=right_sc, parent=101),
        mp.make_layer(4, "cacto_corpo", op, sh_body, anchor=(254, 250), scale=body_sc, parent=101),
        mp.make_layer(3, "cacto_braco_esq", op, sh_left, anchor=(190, 212), scale=left_sc, parent=101),
        mp.make_layer(2, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(1, "perna_esq", op, leg_l, anchor=(233, 395), parent=100),
        mp.make_layer(11, "perna_dir", op, leg_r, anchor=(279, 395), parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464)),
        cactus_ctrl, root_ctrl,
    ]
    return mp.build_lottie_doc("kaktu_livro_crescimento", op, layers)


# ==============================================================================
# 2. MANDACARU AVISOU QUE VAI CHOVER! (Andando -> flor brota -> guarda-chuva -> chuva!)
# ==============================================================================
def build_chuva_guardachuva(flor_shapes):
    op = 150  # 5.0s @ 30fps, loop infinito!
    leg_l, leg_r = mp.shapes_legs("neutro")
    arm_l_sh, arm_r_sh = mp.shapes_arms("neutro")

    # Caminhada alegre em loop continuo (6 passos completos em 150f = 25f por passo!)
    walk_y = mp.kf_vec([(t, [256, 462 if (i % 2 == 0) else 454]) for i, t in enumerate(range(0, 151, 15))], is_pos=True)
    walk_rot = mp.kf_1d([(t, -2.5 if (i % 2 == 0) else 2.5) for i, t in enumerate(range(0, 151, 15))])
    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(256, 456), pos=walk_y, rot=walk_rot, scale=[88, 88])
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=mp.kf_1d([(0, -2), (75, 2), (150, -2)]), parent=100)

    leg_l_rot = mp.kf_1d([(t, 18 if (i % 2 == 0) else -18) for i, t in enumerate(range(0, 151, 15))])
    leg_r_rot = mp.kf_1d([(t, -18 if (i % 2 == 0) else 18) for i, t in enumerate(range(0, 151, 15))])
    arm_l_rot = mp.kf_1d([(t, -14 if (i % 2 == 0) else 14) for i, t in enumerate(range(0, 151, 15))])
    # Braco direito balanca andando e levanta p/ segurar o guarda-chuva (48..126)!
    arm_r_rot = mp.kf_1d([(0, 12), (15, -12), (30, 12), (46, -10), (54, -42), (124, -42), (135, -10), (150, 12)])

    # Flor brota no cacto como sinal de chuva (24..38) e recolhe no fim (130..144)!
    flor_sc = spring_kf(24, 38, 130, 144, op, over=1.55)

    # Guarda-chuva minimalista (cabo discreto a direita + copinha listrada acima do cacto, bem dentro do 512x512!)
    # Posicionado em x=262, topo y=38..92 (como root_ctrl tem scale 88% e y=462, fica super confortavel dentro do quadro!)
    pole = mp.poly_path([(348, 286), (348, 86), (348, 56)], False)
    hook = mp.path_from_cubics((348, 286), [((348, 298), (336, 298), (336, 288))], False)
    canopy = mp.path_from_cubics((148, 88), [
        ((164, 24), (242, 14), (262, 14)),
        ((282, 14), (360, 24), (376, 88)),
        ((342, 74), (316, 74), (294, 88)),
        ((274, 74), (250, 74), (230, 88)),
        ((208, 74), (182, 74), (148, 88)),
    ], True)
    stripe_mid = mp.path_from_cubics((230, 88), [
        ((236, 38), (248, 16), (262, 14)),
        ((276, 16), (288, 38), (294, 88)),
        ((274, 74), (250, 74), (230, 88)),
    ], True)
    umb_handle_bar = mp.path_from_cubics((262, 14), [((262, 6), (262, 6), (262, 2))], False)
    # Cabo inclinado vindo da mao direita (348, 280) ate o centro da copa (262, 82)
    shaft = mp.poly_path([(346, 274), (262, 74)], False)
    umb_sh = [
        mp.shape_stroke(shaft, mp.C_INK, 5.2, nm="shf"),
        mp.shape_stroke(umb_handle_bar, mp.C_INK, 5.0, nm="tip"),
        mp.shape_fill(canopy, mp.C_POT, nm="can"),
        mp.shape_fill(stripe_mid, mp.C_TEAL, nm="str"),
        mp.shape_stroke(canopy, mp.C_INK, 4.8, nm="cans"),
    ]
    umb_sc = spring_kf(48, 62, 122, 134, op, over=1.35)

    # Gotinhas delicadas de chuva caindo (66..122) — somem ANTES de atravessar o guarda-chuva!
    rain_layers = []
    drops = [(150, 42, 66), (210, 26, 72), (274, 22, 69), (332, 34, 75), (384, 52, 70), (112, 84, 74)]
    for idx, (rx, ry, t_st) in enumerate(drops):
        dpath = mp.poly_path([(rx, ry), (rx - 4, ry + 14)], False)
        sh_d = [mp.shape_stroke(dpath, mp.C_WATER, 3.6, nm=f"rn{idx}")]
        # 2 ciclos de queda entre t_st e 122
        t_m1 = t_st + 18
        t_m2 = t_st + 36
        pos_d = mp.kf_vec([
            (0, [rx, ry - 18]), (t_st, [rx, ry - 18]), (t_m1, [rx - 8, ry + 26]),
            (t_m1 + 1, [rx, ry - 18]), (t_m2, [rx - 8, ry + 26]), (op, [rx, ry - 18]),
        ], is_pos=True)
        opa_d = mp.kf_1d([
            (0, 0), (t_st - 1, 0), (t_st + 3, 90), (t_m1 - 3, 90), (t_m1, 0),
            (t_m1 + 3, 90), (t_m2 - 3, 90), (t_m2, 0), (op, 0),
        ])
        rain_layers.append(mp.make_layer(30 + idx, f"chuva_{idx}", op, sh_d, anchor=(rx, ry), pos=pos_d, opacity=opa_d))

    # Olhos: normal andando -> feliz quando esta protegido da chuva!
    e_norm_op = mp.kf_1d([(0, 100), (62, 100), (64, 0), (126, 0), (128, 100), (150, 100)])
    e_hap_op = mp.kf_1d([(0, 0), (62, 0), (64, 100), (126, 100), (128, 0), (150, 0)])

    layers = rain_layers + [
        mp.make_layer(20, "guarda_chuva", op, umb_sh, anchor=(346, 274), scale=umb_sc, parent=100),
        mp.make_layer(10, "flor", op, flor_shapes, anchor=mp.DAISY_ANCHOR, scale=flor_sc, parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos_feliz", op, mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=e_hap_op, parent=100),
        mp.make_layer(8, "olhos_norm", op, mp.shapes_eyes("normal"), anchor=(254, 328), opacity=e_norm_op, parent=100),
        mp.make_layer(7, "boca", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), parent=100),
        mp.make_layer(6, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(5, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(4, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(3, "braco_esq", op, arm_l_sh, anchor=(178, 326), rot=arm_l_rot, parent=100),
        mp.make_layer(2, "braco_dir", op, arm_r_sh, anchor=(328, 326), rot=arm_r_rot, parent=100),
        mp.make_layer(1, "perna_esq", op, leg_l, anchor=(233, 395), rot=leg_l_rot, parent=100),
        mp.make_layer(11, "perna_dir", op, leg_r, anchor=(279, 395), rot=leg_r_rot, parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464)),
        cactus_ctrl, root_ctrl,
    ]
    return mp.build_lottie_doc("kaktu_chuva_guardachuva", op, layers)


# ==============================================================================
# 3. MANDU SE REGA (Sem flor -> rega -> flor nasce PETALA POR PETALA -> petalas caem suaves!)
# ==============================================================================
def build_se_rega():
    op = 150  # 5.0s @ 30fps, loop infinito!
    leg_l, leg_r = mp.shapes_legs("neutro")
    arm_l_sh, arm_r_wave = mp.shapes_arms("aceno")

    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(256, 456), pos=[256, 460], scale=mp.kf_vec([
        (0, [94, 94]), (30, [96, 91]), (75, [93, 96]), (115, [95, 93]), (150, [94, 94]),
    ]))
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=mp.kf_1d([
        (0, 0), (26, -3), (44, 2), (80, -1.5), (120, 1.5), (150, 0),
    ]), parent=100)

    # Regadorzinho minimalista (pequeno, proporcional, na mao direita acima do cacto!)
    # Centro em (386, 168), bico apontando pra esquerda/baixo em direcao ao cacto!
    can_body = mp.path_from_cubics((364, 150), [
        ((378, 146), (394, 146), (404, 152)), ((406, 166), (404, 180), (398, 188)),
        ((384, 192), (370, 192), (360, 186)), ((358, 174), (360, 160), (364, 150)),
    ], True)
    can_spout = mp.poly_path([(362, 172), (334, 156), (336, 148), (363, 162)], True)
    can_handle = mp.path_from_cubics((402, 156), [((420, 156), (420, 184), (399, 184))], False)
    can_sh = [
        mp.shape_stroke(can_handle, mp.C_INK, 4.4, nm="hd"),
        mp.shape_fill(can_spout, mp.C_POT_HI, nm="sp"), mp.shape_stroke(can_spout, mp.C_INK, 3.8, nm="sps"),
        mp.shape_fill(can_body, mp.C_TEAL, nm="bd"), mp.shape_stroke(can_body, mp.C_INK, 4.2, nm="bds"),
    ]
    can_sc = spring_kf(4, 14, 42, 50, op, over=1.30)
    can_rot = mp.kf_1d([(0, 0), (14, 0), (22, -26), (38, -26), (46, 0), (150, 0)])

    # 3 gotinhas azuis caindo do bico do regador (330, 158) sobre o cacto (270..295, 115..165)!
    drop_layers = []
    for k, (dx, dy, t0) in enumerate([(326, 158, 18), (316, 162, 24), (322, 160, 30)]):
        dp = mp.path_from_cubics((dx, dy - 7), [((dx + 5, dy), (dx + 6, dy + 5), (dx, dy + 8)), ((dx - 6, dy + 5), (dx - 5, dy), (dx, dy - 7))], True)
        sh_d = [mp.shape_fill(dp, mp.C_WATER, nm="d"), mp.shape_stroke(dp, mp.C_INK, 2.0, nm="ds")]
        p_d = mp.kf_vec([(0, [dx, dy]), (t0, [dx, dy]), (t0 + 13, [dx - 34, dy + 42]), (op, [dx, dy])], is_pos=True)
        o_d = mp.kf_1d([(0, 0), (t0 - 1, 0), (t0 + 2, 100), (t0 + 10, 100), (t0 + 14, 0), (op, 0)])
        drop_layers.append(mp.make_layer(40 + k, f"gota_{k}", op, sh_d, anchor=(dx, dy), pos=p_d, opacity=o_d, parent=100))

    # Braco direito sobe segurando regador (4..48) e relaxa depois!
    arm_r_rot = mp.kf_1d([(0, 18), (12, -14), (42, -14), (54, 18), (150, 18)])

    # FLOR NASCENDO PETALA POR PETALA (10 camadas independentes!) + CAINDO SUAVE COM FADE OUT!
    cx, cy = mp.DAISY_ANCHOR
    n_petals = 10
    start_deg = -96.0
    petal_layers = []
    for k in range(n_petals):
        ang = start_deg + k * (360.0 / n_petals)
        rad = math.radians(ang)
        pcx = cx + math.cos(rad) * 25.8
        pcy = cy + math.sin(rad) * 25.8
        ep = mp.ellipse_path(pcx, pcy, 18.2, 8.9, rot_deg=ang)
        p_sh = [mp.shape_stroke(ep, mp.C_INK, 6.0, nm="po"), mp.shape_fill(ep, mp.C_WHITE, nm="pf")]

        t_bloom = 50 + k * 2      # nasce 1 petala a cada 2 frames em sentido horario!
        t_fall0 = 104 + (k % 5) * 3  # caem em pequenas ondas suaves!
        t_fall1 = t_fall0 + 26
        drift_x = math.cos(rad) * 36.0 + (14.0 if k % 2 == 0 else -14.0)

        p_sc = mp.kf_vec([
            (0, [0, 0]), (t_bloom, [0, 0]), (t_bloom + 7, [114, 114]), (t_bloom + 11, [100, 100]),
            (t_fall1, [85, 85]), (t_fall1 + 1, [0, 0]), (op, [0, 0]),
        ])
        p_pos = mp.kf_vec([
            (0, [cx, cy]), (t_fall0, [cx, cy]),
            (t_fall0 + 13, [cx + drift_x * 0.55, cy + 125]),
            (t_fall1, [cx + drift_x, cy + 275]),
            (t_fall1 + 1, [cx, cy]), (op, [cx, cy]),
        ], is_pos=True)
        p_rot = mp.kf_1d([
            (0, 0), (t_fall0, 0),
            (t_fall0 + 13, 28 if k % 2 == 0 else -28),
            (t_fall1, -22 if k % 2 == 0 else 22),
            (t_fall1 + 1, 0), (op, 0),
        ])
        p_opa = mp.kf_1d([
            (0, 0), (t_bloom, 0), (t_bloom + 2, 100),
            (t_fall0 + 14, 100), (t_fall1, 0), (op, 0),
        ])
        petal_layers.append(mp.make_layer(50 + k, f"petala_{k}", op, p_sh, anchor=(cx, cy), pos=p_pos, rot=p_rot, scale=p_sc, opacity=p_opa, parent=101))

    # Miolo estrelado dourado #FDAD0C nasce por ultimo (t=70..80) e some suavemente quando as petalas caem (108..122)!
    s_pts = []
    for k in range(20):
        ang = math.radians(start_deg + k * 18.0)
        r = 25.2 if k % 2 == 0 else 16.6
        s_pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    star_sh = [mp.shape_fill(mp.poly_path(s_pts, True), mp.C_GOLD, nm="star")]
    star_sc = spring_kf(70, 82, 110, 124, op, over=1.45)
    star_layer = mp.make_layer(65, "flor_miolo", op, star_sh, anchor=(cx, cy), scale=star_sc, parent=101)

    # Olhos felizes durante o banho + admirando a flor (20..108)
    e_norm_op = mp.kf_1d([(0, 100), (19, 100), (21, 0), (108, 0), (110, 100), (150, 100)])
    e_hap_op = mp.kf_1d([(0, 0), (19, 0), (21, 100), (108, 100), (110, 0), (150, 0)])

    layers = drop_layers + [
        mp.make_layer(70, "regador", op, can_sh, anchor=(384, 170), scale=can_sc, rot=can_rot, parent=100),
        star_layer,
    ] + petal_layers + [
        mp.make_layer(9, "olhos_feliz", op, mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=e_hap_op, parent=100),
        mp.make_layer(8, "olhos_norm", op, mp.shapes_eyes("normal"), anchor=(254, 328), opacity=e_norm_op, parent=100),
        mp.make_layer(7, "boca", op, mp.shapes_mouth("sorriso"), anchor=(254, 348), parent=100),
        mp.make_layer(6, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(5, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(4, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(3, "braco_esq", op, arm_l_sh, anchor=(178, 326), parent=100),
        mp.make_layer(2, "braco_dir", op, arm_r_wave, anchor=(328, 326), rot=arm_r_rot, parent=100),
        mp.make_layer(1, "perna_esq", op, leg_l, anchor=(233, 395), parent=100),
        mp.make_layer(11, "perna_dir", op, leg_r, anchor=(279, 395), parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464)),
        cactus_ctrl, root_ctrl,
    ]
    return mp.build_lottie_doc("kaktu_se_rega", op, layers)


# ==============================================================================
# 4. MANDU ABRACA AMIGOS PLANTINHAS (Marketplace: celular -> puuf -> 2 plantinhas -> abraco!)
# ==============================================================================
def build_friend_plant(cx, cy, kind="suculenta"):
    """Plantinha amiga compacta com rostinho fofo no vaso!"""
    # Vasinho compacto
    pb = mp.path_from_cubics((cx - 34, cy - 52), [
        ((cx - 12, cy - 48), (cx + 12, cy - 48), (cx + 34, cy - 52)),
        ((cx + 28, cy - 16), (cx + 24, cy - 4), (cx + 20, cy)),
        ((cx + 8, cy + 6), (cx - 8, cy + 6), (cx - 20, cy)),
        ((cx - 24, cy - 4), (cx - 28, cy - 16), (cx - 34, cy - 52)),
    ], True)
    rim = mp.poly_path([(cx - 38, cy - 64), (cx + 38, cy - 64), (cx + 35, cy - 50), (cx - 35, cy - 50)], True)
    pot_col = "#F3CFA4" if kind == "suculenta" else "#F2A87C"

    # Perninhas curtinhas
    ll = mp.poly_path([(cx - 10, cy + 2), (cx - 10, cy + 16)], False)
    lr = mp.poly_path([(cx + 10, cy + 2), (cx + 10, cy + 16)], False)
    fl = mp.ellipse_path(cx - 14, cy + 18, 9, 4.5)
    fr = mp.ellipse_path(cx + 14, cy + 18, 9, 4.5)

    # Plantinha no topo
    plant = []
    if kind == "suculenta":
        for ang, dx, dy, rx, ry in [(-35, -22, -76, 13, 22), (35, 22, -76, 13, 22), (-14, -10, -86, 13, 24), (14, 10, -86, 13, 24), (0, 0, -90, 14, 24)]:
            ep = mp.ellipse_path(cx + dx, cy + dy, rx, ry, rot_deg=ang)
            plant.extend([mp.shape_fill(ep, "#6AB388", nm="sp"), mp.shape_stroke(ep, mp.C_INK, 4.0, nm="sps")])
    else:
        st1 = mp.path_from_cubics((cx - 4, cy - 60), [((cx - 12, cy - 82), (cx - 18, cy - 92), (cx - 22, cy - 98))], False)
        st2 = mp.path_from_cubics((cx + 4, cy - 60), [((cx + 12, cy - 86), (cx + 20, cy - 96), (cx + 22, cy - 102))], False)
        lf1 = mp.ellipse_path(cx - 24, cy - 102, 20, 13, rot_deg=-25)
        lf2 = mp.ellipse_path(cx + 22, cy - 106, 21, 14, rot_deg=28)
        plant = [
            mp.shape_stroke(st1, mp.C_RIB, 4.2, nm="st1"), mp.shape_stroke(st2, mp.C_RIB, 4.2, nm="st2"),
            mp.shape_fill(lf1, "#4E9F72", nm="l1"), mp.shape_stroke(lf1, mp.C_INK, 4.0, nm="l1s"),
            mp.shape_fill(lf2, "#5CB583", nm="l2"), mp.shape_stroke(lf2, mp.C_INK, 4.0, nm="l2s"),
        ]

    # Rostinho feliz (^ ^) no vaso!
    el = mp.path_from_cubics((cx - 18, cy - 30), [((cx - 15, cy - 36), (cx - 7, cy - 36), (cx - 4, cy - 30))], False)
    er = mp.path_from_cubics((cx + 4, cy - 30), [((cx + 7, cy - 36), (cx + 15, cy - 36), (cx + 18, cy - 30))], False)
    mo = mp.path_from_cubics((cx - 7, cy - 22), [((cx - 3, cy - 15), (cx + 3, cy - 15), (cx + 7, cy - 22))], False)

    return [
        mp.shape_stroke(ll, mp.C_INK, 4.6, nm="ll"), mp.shape_fill(fl, mp.C_INK, nm="fl"),
        mp.shape_stroke(lr, mp.C_INK, 4.6, nm="lr"), mp.shape_fill(fr, mp.C_INK, nm="fr"),
    ] + plant + [
        mp.shape_fill(pb, pot_col, nm="pb"), mp.shape_stroke(pb, mp.C_INK, 4.2, nm="pbs"),
        mp.shape_fill(rim, pot_col, nm="rm"), mp.shape_stroke(rim, mp.C_INK, 4.2, nm="rms"),
        mp.shape_stroke(el, mp.C_INK, 3.6, nm="el"), mp.shape_stroke(er, mp.C_INK, 3.6, nm="er"),
        mp.shape_stroke(mo, mp.C_INK, 3.6, nm="mo"),
    ]


def shapes_puff_cloud(cx, cy):
    blobs = [(cx, cy, 28), (cx - 24, cy + 6, 20), (cx + 24, cy + 6, 20), (cx - 12, cy - 16, 19), (cx + 14, cy - 14, 18)]
    out = [mp.shape_stroke(mp.ellipse_path(x, y, r, r), mp.C_INK, 5.0, nm=f"po{i}") for i, (x, y, r) in enumerate(blobs)]
    out += [mp.shape_fill(mp.ellipse_path(x, y, r, r), mp.C_WHITE, nm=f"pf{i}") for i, (x, y, r) in enumerate(blobs)]
    return out


def build_abraca_plantinhas(flor_shapes):
    op = 150  # 5.0s @ 30fps, loop infinito!
    leg_l, leg_r = mp.shapes_legs("neutro")
    arm_l_n, arm_r_n = mp.shapes_arms("neutro")

    # Mandu em escala 76% no centro para caber ele + 2 plantinhas com folga total nas laterais!
    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(256, 456), pos=[256, 444], scale=mp.kf_vec([
        (0, [76, 76]), (58, [76, 76]), (74, [79, 74]), (98, [76, 76]), (150, [76, 76]),
    ]))
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=mp.kf_1d([(0, 0), (75, 2.5), (105, -2.5), (150, 0)]), parent=100)

    # Celularzinho minimalista (0..42 e 136..150)
    ph = mp.poly_path([(236, 356), (272, 356), (272, 408), (236, 408)], True)
    sc_r = mp.poly_path([(240, 363), (268, 363), (268, 398), (240, 398)], True)
    phone_sh = [
        mp.shape_fill(ph, mp.C_INK, nm="ph"),
        mp.shape_fill(sc_r, "#E6F4F2", nm="scr"),
        mp.shape_fill(mp.ellipse_path(254, 380, 6, 6), mp.C_TEAL, nm="ico"),
    ]
    phone_sc = mp.kf_vec([
        (0, [100, 100]), (12, [106, 106]), (16, [100, 100]), (24, [106, 106]), (28, [100, 100]),
        (38, [100, 100]), (45, [0, 0]), (134, [0, 0]), (144, [100, 100]), (150, [100, 100]),
    ])

    # Bracos de abraco que se esticam envolvendo as 2 plantinhas (52..112)!
    hug_l = [mp.shape_stroke(mp.path_from_cubics((178, 326), [((120, 316), (62, 322), (46, 362))], False), mp.C_INK, 7.2, nm="hl"),
             mp.shape_fill(mp.ellipse_path(44, 368, 11, 11), mp.C_INK, nm="hlm")]
    hug_r = [mp.shape_stroke(mp.path_from_cubics((328, 326), [((386, 316), (444, 322), (460, 362))], False), mp.C_INK, 7.2, nm="hr"),
             mp.shape_fill(mp.ellipse_path(462, 368, 11, 11), mp.C_INK, nm="hrm")]

    arms_norm_op = mp.kf_1d([(0, 100), (50, 100), (53, 0), (114, 0), (117, 100), (150, 100)])
    arms_hug_op = mp.kf_1d([(0, 0), (50, 0), (53, 100), (114, 100), (117, 0), (150, 0)])
    hug_l_sc = mp.kf_vec([(0, [40, 100]), (52, [40, 100]), (64, [105, 100]), (108, [105, 100]), (116, [40, 100]), (150, [40, 100])])
    hug_r_sc = mp.kf_vec([(0, [40, 100]), (52, [40, 100]), (64, [105, 100]), (108, [105, 100]), (116, [40, 100]), (150, [40, 100])])

    # 2 plantinhas amiguinhas surgem no PUUF (t=40..50) e encostam no abraco (60..108)!
    fr_l_sc = spring_kf(40, 52, 122, 132, op, over=1.50)
    fr_r_sc = spring_kf(42, 54, 122, 132, op, over=1.50)
    fr_l_pos = mp.kf_vec([(0, [112, 422]), (54, [112, 422]), (66, [132, 422]), (106, [132, 422]), (118, [112, 422]), (150, [112, 422])], is_pos=True)
    fr_r_pos = mp.kf_vec([(0, [400, 422]), (54, [400, 422]), (66, [380, 422]), (106, [380, 422]), (118, [400, 422]), (150, [400, 422])], is_pos=True)
    fr_l_rot = mp.kf_1d([(0, 0), (56, 0), (68, 9), (104, 9), (116, 0), (150, 0)])
    fr_r_rot = mp.kf_1d([(0, 0), (56, 0), (68, -9), (104, -9), (116, 0), (150, 0)])

    # Nuvens de PUUF na entrada (36..48) e na saida (122..134)!
    def puff_anim(cx, cy, ind):
        sc = mp.kf_vec([(0, [0, 0]), (36, [0, 0]), (42, [115, 115]), (48, [135, 135]), (122, [0, 0]), (128, [115, 115]), (134, [135, 135]), (150, [0, 0])])
        opa = mp.kf_1d([(0, 0), (36, 0), (39, 95), (48, 0), (122, 0), (125, 95), (134, 0), (150, 0)])
        return mp.make_layer(ind, f"puuf_{ind}", op, shapes_puff_cloud(cx, cy), anchor=(cx, cy), scale=sc, opacity=opa)

    # Coracaozinho subindo no momento do abraco (68..110)
    ht_sh = [mp.shape_fill(mp.heart_path(256, 134, 1.35), mp.C_CORAL, nm="h"), mp.shape_stroke(mp.heart_path(256, 134, 1.35), mp.C_INK, 2.4, nm="hs")]
    ht_pos = mp.kf_vec([(0, [256, 152]), (66, [256, 152]), (94, [256, 102]), (112, [256, 92]), (150, [256, 152])], is_pos=True)
    ht_sc = spring_kf(66, 76, 102, 112, op, over=1.40)

    # Olhos normais no celular -> felizes (^ ^) no abraco!
    e_norm_op = mp.kf_1d([(0, 100), (54, 100), (56, 0), (116, 0), (118, 100), (150, 100)])
    e_hap_op = mp.kf_1d([(0, 0), (54, 0), (56, 100), (116, 100), (118, 0), (150, 0)])

    sh_shadow_wide = [mp.shape_fill(mp.ellipse_path(256, 448, 176, 14), mp.C_INK, opacity=11, nm="sombra")]

    layers = [
        mp.make_layer(40, "coracao_abraco", op, ht_sh, anchor=(256, 134), pos=ht_pos, scale=ht_sc),
        puff_anim(112, 370, 38),
        puff_anim(400, 370, 39),
        mp.make_layer(35, "braco_abraco_esq", op, hug_l, anchor=(178, 326), scale=hug_l_sc, opacity=arms_hug_op, parent=100),
        mp.make_layer(34, "braco_abraco_dir", op, hug_r, anchor=(328, 326), scale=hug_r_sc, opacity=arms_hug_op, parent=100),
        mp.make_layer(33, "celular", op, phone_sh, anchor=(254, 382), scale=phone_sc, parent=100),
        mp.make_layer(31, "amiga_suculenta", op, build_friend_plant(112, 422, "suculenta"), anchor=(112, 422), pos=fr_l_pos, rot=fr_l_rot, scale=fr_l_sc),
        mp.make_layer(32, "amiga_folhagem", op, build_friend_plant(400, 422, "folhagem"), anchor=(400, 422), pos=fr_r_pos, rot=fr_r_rot, scale=fr_r_sc),
        mp.make_layer(10, "flor", op, flor_shapes, anchor=mp.DAISY_ANCHOR, parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos_feliz", op, mp.shapes_eyes("feliz"), anchor=(254, 328), opacity=e_hap_op, parent=100),
        mp.make_layer(8, "olhos_norm", op, mp.shapes_eyes("normal"), anchor=(254, 328), opacity=e_norm_op, parent=100),
        mp.make_layer(7, "boca", op, mp.shapes_mouth("risada"), anchor=(254, 348), parent=100),
        mp.make_layer(6, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(5, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(4, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(3, "braco_esq", op, arm_l_n, anchor=(178, 326), opacity=arms_norm_op, parent=100),
        mp.make_layer(2, "braco_dir", op, arm_r_n, anchor=(328, 326), opacity=arms_norm_op, parent=100),
        mp.make_layer(1, "perna_esq", op, leg_l, anchor=(233, 395), parent=100),
        mp.make_layer(11, "perna_dir", op, leg_r, anchor=(279, 395), parent=100),
        mp.make_layer(99, "sombra_chao", op, sh_shadow_wide, anchor=(256, 448)),
        cactus_ctrl, root_ctrl,
    ]
    return mp.build_lottie_doc("kaktu_abraca_plantinhas", op, layers)


# ==============================================================================
# 5. CLIMA — VENTO FORTE (ZERO desenho de vento! Pura atuacao + flor palmeira!)
# ==============================================================================
def build_vento_forte(flor_shapes):
    op = 90  # 3.0s @ 30fps, loop infinito!
    leg_l, leg_r = mp.shapes_legs("neutro")
    arm_l_hip, arm_r_hip = mp.shapes_arms("cintura")

    # Corpo inclinado firme CONTRA o vento (-14 a -18 graus p/ esquerda) lutando p/ caminhar!
    root_rot = mp.kf_1d([(0, -15), (15, -19), (30, -13), (45, -18), (60, -14), (75, -19), (90, -15)])
    root_pos = mp.kf_vec([(0, [252, 460]), (15, [246, 456]), (30, [254, 461]), (45, [246, 456]), (60, [254, 461]), (75, [246, 456]), (90, [252, 460])], is_pos=True)
    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(256, 456), pos=root_pos, rot=root_rot, scale=[90, 90])

    # Cacto enverga um pouco pra tras (direita) empurrado pela rajada invisivel!
    cactus_rot = mp.kf_1d([(0, 8), (15, 13), (30, 7), (45, 14), (60, 8), (75, 13), (90, 8)])
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=cactus_rot, parent=100)

    # A FLOR ESTILO PALMEIRA SOPRADA PELO VENDAVAL (balanco forte + esticadinha aerodinamica!)
    flor_rot = mp.kf_1d([(0, 18), (8, 34), (16, 20), (26, 38), (36, 16), (46, 36), (56, 22), (66, 38), (76, 18), (83, 32), (90, 18)])
    flor_sc = mp.kf_vec([(0, [110, 88]), (15, [118, 82]), (30, [106, 92]), (45, [120, 80]), (60, [108, 90]), (75, [118, 82]), (90, [110, 88])])

    # Passinhos firmes e curtos tentando avancar contra o vento
    leg_l_rot = mp.kf_1d([(0, 22), (15, -16), (30, 22), (45, -16), (60, 22), (75, -16), (90, 22)])
    leg_r_rot = mp.kf_1d([(0, -16), (15, 22), (30, -16), (45, 22), (60, -16), (75, 22), (90, -16)])

    # Olhinhos fofos semicerrados de esforco (> <) + boquinha determinada
    el_sq = mp.poly_path([(214, 322), (236, 328), (214, 335)], False)
    er_sq = mp.poly_path([(294, 322), (272, 328), (294, 335)], False)
    eyes_effort = [mp.shape_stroke(el_sq, mp.C_INK, 4.6, nm="el"), mp.shape_stroke(er_sq, mp.C_INK, 4.6, nm="er")]
    mouth_det = [mp.shape_stroke(mp.path_from_cubics((244, 349), [((250, 346), (258, 346), (264, 349))], False), mp.C_INK, 4.4, nm="md")]

    layers = [
        mp.make_layer(10, "flor", op, flor_shapes, anchor=mp.DAISY_ANCHOR, rot=flor_rot, scale=flor_sc, parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos", op, eyes_effort, anchor=(254, 328), parent=100),
        mp.make_layer(8, "boca", op, mouth_det, anchor=(254, 348), parent=100),
        mp.make_layer(7, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(6, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(5, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(4, "braco_esq", op, arm_l_hip, anchor=(178, 326), parent=100),
        mp.make_layer(3, "braco_dir", op, arm_r_hip, anchor=(328, 326), parent=100),
        mp.make_layer(2, "perna_esq", op, leg_l, anchor=(233, 395), rot=leg_l_rot, parent=100),
        mp.make_layer(1, "perna_dir", op, leg_r, anchor=(279, 395), rot=leg_r_rot, parent=100),
        mp.make_layer(99, "sombra_chao", op, mp.shapes_shadow(), anchor=(256, 464)),
        cactus_ctrl, root_ctrl,
    ]
    return mp.build_lottie_doc("kaktu_vento_forte", op, layers)


# ==============================================================================
# 6. CLIMA — CHUVA NA POCA (1 elemento: poca azulzinha + pulinhos felizes + mini splash!)
# ==============================================================================
def build_chuva_poca(flor_shapes):
    op = 90  # 3.0s @ 30fps (3 pulinhos alegres em circulo, loop infinito!)
    leg_l, leg_r = mp.shapes_legs("pulando")
    arm_l_ch, arm_r_ch = mp.shapes_arms("comemorando")

    # 3 pulinhos felizes em trajetoria circular dentro da poca (0..30, 30..60, 60..90)
    root_pos = mp.kf_vec([
        (0, [256, 456]), (7, [242, 418]), (15, [236, 454]),
        (22, [256, 420]), (30, [276, 454]),
        (37, [268, 418]), (45, [256, 458]),
        (52, [242, 420]), (60, [236, 454]),
        (67, [256, 418]), (75, [274, 454]),
        (82, [266, 420]), (90, [256, 456]),
    ], is_pos=True)
    root_sc = mp.kf_vec([
        (0, [94, 84]), (7, [85, 95]), (15, [95, 84]),
        (22, [85, 95]), (30, [95, 84]),
        (37, [85, 95]), (45, [95, 84]),
        (52, [85, 95]), (60, [95, 84]),
        (67, [85, 95]), (75, [95, 84]),
        (82, [85, 95]), (90, [94, 84]),
    ])
    root_rot = mp.kf_1d([(0, 0), (15, -6), (30, 6), (45, 0), (60, -6), (75, 6), (90, 0)])
    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(256, 456), pos=root_pos, scale=root_sc, rot=root_rot)
    cactus_ctrl = mp.make_null(101, "cactus_ctrl", op, anchor=(254, 250), rot=mp.kf_1d([(0, 0), (22, 4), (45, -4), (67, 4), (90, 0)]), parent=100)

    arm_l_rot = mp.kf_1d([(0, -10), (15, 8), (30, -10), (45, 8), (60, -10), (75, 8), (90, -10)])
    arm_r_rot = mp.kf_1d([(0, 10), (15, -8), (30, 10), (45, -8), (60, 10), (75, -8), (90, 10)])
    flor_rot = mp.kf_1d([(0, -8), (15, 8), (30, -8), (45, 8), (60, -8), (75, 8), (90, -8)])

    # UNICO ELEMENTO EXTERNO: Poca d'agua azulzinha minimalista + ondinha + splash levissimo!
    puddle_sh = [
        mp.shape_fill(mp.ellipse_path(256, 462, 128, 22), "#7AD4FA", 90, nm="poca"),
        mp.shape_stroke(mp.ellipse_path(256, 462, 128, 22), "#38A8DF", 3.0, 85, nm="pocas"),
        mp.shape_fill(mp.ellipse_path(236, 458, 52, 7), "#C9F0FF", 70, nm="brilho"),
    ]
    # Ondinha suave a cada aterrissagem (t=0, 15, 30, 45, 60, 75)
    ripple_sh = [mp.shape_stroke(mp.ellipse_path(256, 462, 106, 16), "#FFFFFF", 2.8, nm="rip")]
    rip_sc = mp.kf_vec([(t, [62, 62] if i % 2 == 0 else [118, 118]) for i, t in enumerate([0, 14, 15, 29, 30, 44, 45, 59, 60, 74, 75, 89, 90])])
    rip_op = mp.kf_1d([(t, 75 if i % 2 == 0 else 0) for i, t in enumerate([0, 14, 15, 29, 30, 44, 45, 59, 60, 74, 75, 89, 90])])

    # 4 gotinhas de splash levissimo subindo dos pezinhos nas batidas!
    splash_layers = []
    sp_specs = [(192, 452, -22, -26, 0), (320, 452, 22, -26, 0), (176, 458, -18, -20, 15), (336, 458, 18, -20, 15)]
    for k, (sx, sy, dx, dy, phase) in enumerate(sp_specs):
        sh_sp = [mp.shape_fill(mp.ellipse_path(sx, sy, 4.5, 4.5), "#56C3F5", nm=f"sp{k}")]
        p_kfs, o_kfs = [], []
        for beat in range(phase, op, 30):
            p_kfs.extend([(beat, [sx, sy]), (beat + 11, [sx + dx, sy + dy]), (beat + 12, [sx, sy])])
            o_kfs.extend([(beat, 95), (beat + 8, 85), (beat + 12, 0)])
        p_kfs.append((op, [sx, sy])); o_kfs.append((op, 0))
        splash_layers.append(mp.make_layer(40 + k, f"splash_{k}", op, sh_sp, anchor=(sx, sy), pos=mp.kf_vec(p_kfs, is_pos=True), opacity=mp.kf_1d(o_kfs)))

    layers = splash_layers + [
        mp.make_layer(10, "flor", op, flor_shapes, anchor=mp.DAISY_ANCHOR, rot=flor_rot, parent=101, already_lottie_order=True),
        mp.make_layer(9, "olhos", op, mp.shapes_eyes("feliz"), anchor=(254, 328), parent=100),
        mp.make_layer(8, "boca", op, mp.shapes_mouth("risada"), anchor=(254, 348), parent=100),
        mp.make_layer(7, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(6, "cacto", op, mp.shapes_cactus(), anchor=(254, 250), parent=101),
        mp.make_layer(5, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(4, "braco_esq", op, arm_l_ch, anchor=(178, 326), rot=arm_l_rot, parent=100),
        mp.make_layer(3, "braco_dir", op, arm_r_ch, anchor=(328, 326), rot=arm_r_rot, parent=100),
        mp.make_layer(2, "perna_esq", op, leg_l, anchor=(233, 395), parent=100),
        mp.make_layer(1, "perna_dir", op, leg_r, anchor=(279, 395), parent=100),
        mp.make_layer(98, "poca_onda", op, ripple_sh, anchor=(256, 462), scale=rip_sc, opacity=rip_op),
        mp.make_layer(99, "poca_agua", op, puddle_sh, anchor=(256, 462)),
        cactus_ctrl, root_ctrl,
    ]
    return mp.build_lottie_doc("kaktu_chuva_poca", op, layers)


# ==============================================================================
# PREVIA HTML INTERATIVA COM TODAS AS 6 NOVAS ANIMACOES + DOWNLOAD .JSON!
# ==============================================================================
def build_preview(items, skins_full):
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Propostas de Animações do Mandú — Prévia Ao Vivo (6 Novas)</title>
<style>
  *{{box-sizing:border-box;}}
  body{{font-family:"Segoe UI",sans-serif;background:#F4F8F7;color:#142220;margin:0;padding:24px 20px 56px;}}
  .wrap{{max-width:1160px;margin:0 auto;}}
  header{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px;margin-bottom:20px;}}
  h1{{margin:0;font-size:24px;font-weight:800;}} .sub{{color:#546966;font-size:13.5px;margin-top:4px;}}
  .bar{{background:#fff;border:1.5px solid #DCE5E3;border-radius:16px;padding:12px 16px;margin-bottom:20px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;}}
  button{{border:1.5px solid #DCE5E3;background:#fff;padding:7px 12px;border-radius:99px;font-weight:700;font-size:12.5px;cursor:pointer;}}
  button.active, button.primary{{background:#0E5C53;color:#fff;border-color:#0E5C53;}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:18px;}}
  .card{{background:#fff;border:1.5px solid #DCE5E3;border-radius:20px;padding:18px;display:flex;flex-direction:column;align-items:center;text-align:center;}}
  .stage{{width:280px;height:280px;border-radius:16px;border:1px solid #E2EAE8;background:#fff;overflow:hidden;}}
  .stage.dark{{background:#141E1D;border-color:#2B3D3B;}}
  .stage.check{{background-color:#F2F5F4;background-image:linear-gradient(45deg,#DDE4E2 25%,transparent 25%),linear-gradient(-45deg,#DDE4E2 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#DDE4E2 75%),linear-gradient(-45deg,transparent 75%,#DDE4E2 75%);background-size:18px 18px;background-position:0 0,0 9px,9px -9px,-9px 0;}}
  .title{{font-weight:800;font-size:16px;margin-top:12px;}}
  .desc{{font-size:13px;color:#546966;margin-top:5px;line-height:1.45;min-height:42px;}}
  .foot{{display:flex;gap:8px;align-items:center;margin-top:12px;}}
  .chip{{font-size:11.5px;font-weight:700;background:#EBF3F1;color:#0E5C53;padding:4px 10px;border-radius:8px;}}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
</head><body><div class="wrap">
<header>
  <div><h1>🌵 Novas Propostas do Mandú — Prévia para Aprovação</h1>
  <div class="sub">6 novas animações Lottie (.json) · 100% vetoriais · Fundo transparente · Loop infinito sem cortes</div></div>
  <div style="display:flex;gap:8px;flex-wrap:wrap;">
    <button id="bgBtn" onclick="cycleBg()">🎨 Fundo: Branco</button>
    <button onclick="window.open('../index.html','_blank')">📚 Ver Biblioteca Principal</button>
  </div>
</header>
<div class="bar"><strong>🌼 Flor Modular (troca ao vivo nas que usam o slot):</strong> <span id="pills"></span></div>
<div class="grid" id="grid"></div>
</div>
<script>
const ITEMS = {json.dumps(items, separators=(",", ":"))};
const SKINS = {json.dumps(skins_full, separators=(",", ":"))};
let sid = "mandacaru_original", bgMode = 0, anims = [];
const bgCls = ["", "check", "dark"], bgLbl = ["🎨 Fundo: Branco", "🏁 Fundo: Transparente", "🌙 Fundo: Escuro"];

function withSkin(raw) {{
  const c = JSON.parse(JSON.stringify(raw));
  const sk = SKINS.find(s => s.id === sid) || SKINS[0];
  const fl = c.layers.find(l => l.nm === "flor");
  if (fl) fl.shapes = JSON.parse(JSON.stringify(sk.shapes));
  return c;
}}
function renderPills() {{
  const box = document.getElementById("pills"); box.innerHTML = "";
  SKINS.forEach(s => {{
    const b = document.createElement("button");
    b.textContent = s.emoji + " " + s.name;
    b.className = s.id === sid ? "active" : "";
    b.onclick = () => {{ sid = s.id; renderPills(); renderGrid(); }};
    box.appendChild(b);
  }});
}}
function renderGrid() {{
  anims.forEach(a => a.destroy()); anims = [];
  const g = document.getElementById("grid"); g.innerHTML = "";
  ITEMS.forEach((it, idx) => {{
    const card = document.createElement("div"); card.className = "card";
    card.innerHTML = `<div class="stage ${{bgCls[bgMode]}}"></div>
      <div class="title">${{it.title}}</div>
      <div class="desc">${{it.desc}}</div>
      <div class="foot"><span class="chip">${{it.kb}} KB · ${{it.dur}}</span><button class="primary" onclick="dl(${{idx}})">⬇ .json</button></div>`;
    g.appendChild(card);
    anims.push(lottie.loadAnimation({{
      container: card.querySelector(".stage"), renderer: "svg", loop: true, autoplay: true,
      animationData: withSkin(it.data)
    }}));
  }});
}}
function cycleBg() {{
  bgMode = (bgMode + 1) % 3;
  document.getElementById("bgBtn").textContent = bgLbl[bgMode];
  document.querySelectorAll(".stage").forEach(s => s.className = "stage " + bgCls[bgMode]);
}}
function dl(idx) {{
  const it = ITEMS[idx];
  const blob = new Blob([JSON.stringify(withSkin(it.data))], {{type:"application/json"}});
  const u = URL.createObjectURL(blob);
  const a = document.createElement("a"); a.href = u; a.download = it.file; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
}}
renderPills(); renderGrid();
</script></body></html>"""
    with open(PREVIEW_OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_propostas.html ({os.path.getsize(PREVIEW_OUT)/1024:.1f} KB)")


if __name__ == "__main__":
    print("=== GERANDO AS 6 NOVAS ANIMACOES DO BRIEFING MARCO & JULIA ===")
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins_full = json.load(f)["skins"]
    flor_orig = skins_full[0]["shapes"]

    specs = [
        ("lottie/cuidados/kaktu_livro_crescimento.json", "📖 1. Quem Lê, Cresce!", "4,5s",
         "Vaso lendo livrinho: a cada página virada o tronco, os braços e a flor do cacto vão crescendo.",
         build_livro_crescimento(flor_orig)),
        ("lottie/luminosidade/kaktu_chuva_guardachuva.json", "☔ 2. Mandacaru Avisou a Chuva!", "5,0s",
         "Mandú andando: a flor brota como sinal, ele abre o guarda-chuva e caem gotinhas leves.",
         build_chuva_guardachuva(flor_orig)),
        ("lottie/cuidados/kaktu_se_rega.json", "🚿 3. Mandú se Rega", "5,0s",
         "Sem flor, rega a si mesmo, a flor nasce pétala por pétala e depois as pétalas caem suaves em fade out.",
         build_se_rega()),
        ("lottie/interacoes/kaktu_abraca_plantinhas.json", "🛍️ 4. Abraça Amigos Plantinhas", "5,0s",
         "Usa o celular, puuf! Surgem 2 plantinhas amigas e ele dá um abraço quentinho (Marketplace).",
         build_abraca_plantinhas(flor_orig)),
        ("lottie/luminosidade/kaktu_vento_forte.json", "💨 5. Vento Forte (Sem Linhas!)", "3,0s",
         "Zero desenho de vento: só atuação corporal contra a ventania e a flor balançando como palmeira.",
         build_vento_forte(flor_orig)),
        ("lottie/luminosidade/kaktu_chuva_poca.json", "💧 6. Dia de Pular na Poça!", "3,0s",
         "1 único elemento (poça azulzinha): bracinhos pro alto pulando feliz com ondinha e splash levíssimo.",
         build_chuva_poca(flor_orig)),
    ]

    preview_items = []
    for rel, title, dur, desc, doc in specs:
        _, kb = save_lottie(rel, doc)
        preview_items.append({"title": title, "dur": dur, "desc": desc, "kb": kb, "file": os.path.basename(rel), "data": doc})

    build_preview(preview_items, skins_full)
    print("\nTodas as 6 animacoes prontas! Abra fabrica/preview_propostas.html no navegador.")
