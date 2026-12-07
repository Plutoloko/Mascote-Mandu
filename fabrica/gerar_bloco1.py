"""
Bloco 1 (Briefing Marco & Julia) — Gerador 100% Python stdlib (zero dependencias, zero tokens!).
Gera:
  1. icones/icone_flor_colorida.svg       (Botao flutuante global — colorido)
  2. icones/icone_flor_pb_preto.svg       (Botao flutuante global — P&B fundo claro)
  3. icones/icone_flor_pb_branco.svg      (Botao flutuante global — P&B fundo escuro/verde)
  4. icones/avatar_mandu_piscada_busto.svg    (Avatar anonimo — enquadramento redondo de busto)
  5. icones/avatar_mandu_piscada_completo.svg (Avatar anonimo — corpo inteiro)
  6. lottie/interacoes/kaktu_splashscreen.json (Splashscreen sem rosto: vaso -> cacto -> flor, loop infinito)
  7. fabrica/preview_bloco1.html          (Previa visual completa para conferir no navegador)
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

import mandu_pecas as mp

ICONES_DIR = os.path.join(REPO_ROOT, "icones")
SPLASH_OUT = os.path.join(REPO_ROOT, "lottie", "interacoes", "kaktu_splashscreen.json")
PREVIEW_OUT = os.path.join(SCRIPT_DIR, "preview_bloco1.html")
os.makedirs(ICONES_DIR, exist_ok=True)
os.makedirs(os.path.dirname(SPLASH_OUT), exist_ok=True)


# ==============================================================================
# UTILITARIO SVG (converte os mesmos caminhos bezier do mandu_pecas para SVG)
# ==============================================================================
def bezier_to_d(bp):
    v, i, o, c = bp["v"], bp["i"], bp["o"], bp["c"]
    n = len(v)
    parts = [f"M {v[0][0]:.2f} {v[0][1]:.2f}"]
    count = n if c else n - 1
    for k in range(count):
        nk = (k + 1) % n
        p0, p1 = v[k], v[nk]
        c1 = (p0[0] + o[k][0], p0[1] + o[k][1])
        c2 = (p1[0] + i[nk][0], p1[1] + i[nk][1])
        if abs(o[k][0]) < 1e-4 and abs(o[k][1]) < 1e-4 and abs(i[nk][0]) < 1e-4 and abs(i[nk][1]) < 1e-4:
            parts.append(f"L {p1[0]:.2f} {p1[1]:.2f}")
        else:
            parts.append(f"C {c1[0]:.2f} {c1[1]:.2f}, {c2[0]:.2f} {c2[1]:.2f}, {p1[0]:.2f} {p1[1]:.2f}")
    if c:
        parts.append("Z")
    return " ".join(parts)

def svg_el(bp, fill="none", stroke="none", sw=0.0, opacity=1.0, pid=None):
    attrs = []
    if pid:
        attrs.append(f'id="{pid}"')
    attrs.append(f'd="{bezier_to_d(bp)}"')
    attrs.append(f'fill="{fill}"')
    if stroke != "none" and sw > 0:
        attrs.append(f'stroke="{stroke}"')
        attrs.append(f'stroke-width="{sw:.2f}"')
        attrs.append('stroke-linecap="round"')
        attrs.append('stroke-linejoin="round"')
    if opacity < 0.999:
        attrs.append(f'opacity="{opacity:.2f}"')
    return f'      <path {" ".join(attrs)} />'


# ==============================================================================
# 1. ICONES SVG DA FLOR DO MANDACARU (Colorida + P&B Preto + P&B Branco)
# ==============================================================================
def flower_geometry_paths(cx=300.0, cy=121.0, n_petals=10, start_deg=-96.0, r_mid=25.8, rx=18.2, ry=8.9, r_star_out=25.2, r_star_in=16.6):
    petals = []
    for k in range(n_petals):
        ang = start_deg + k * (360.0 / n_petals)
        rad = math.radians(ang)
        petals.append(mp.ellipse_path(cx + math.cos(rad) * r_mid, cy + math.sin(rad) * r_mid, rx, ry, rot_deg=ang))
    core = mp.ellipse_path(cx, cy, r_mid * 0.72, r_mid * 0.72)

    # Notches entre petalas
    half = math.radians(180.0 / n_petals)
    ch, sh = math.cos(half), math.sin(half)
    A = (ch / rx) ** 2 + (sh / ry) ** 2
    B = -2.0 * r_mid * ch / (rx ** 2)
    C = (r_mid / rx) ** 2 - 1.0
    valley_r = (-B + math.sqrt(max(0.0, B * B - 4.0 * A * C))) / (2.0 * A)
    notches = []
    for k in range(n_petals):
        va = math.radians(start_deg + (k + 0.5) * (360.0 / n_petals))
        p_out = (cx + math.cos(va) * (valley_r + 0.8), cy + math.sin(va) * (valley_r + 0.8))
        p_in = (cx + math.cos(va) * max(18.0, valley_r - 5.6), cy + math.sin(va) * max(18.0, valley_r - 5.6))
        notches.append(mp.poly_path([p_out, p_in], closed=False))

    # Estrela dourada de 10 pontas
    pts = []
    step = 360.0 / (n_petals * 2)
    for k in range(n_petals * 2):
        ang = math.radians(start_deg + k * step)
        r = r_star_out if k % 2 == 0 else r_star_in
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    star = mp.poly_path(pts, closed=True)
    return petals, core, notches, star


def build_flower_icons():
    petals, core, notches, star = flower_geometry_paths(cx=64.0, cy=64.0)
    vb = 'viewBox="12 12 104 104" width="128" height="128"'

    # 1a. Colorida (contorno 6.8 para ficar nitida mesmo em 48px no botao flutuante!)
    col_els = []
    for idx, p in enumerate(petals):
        col_els.append(svg_el(p, stroke=mp.C_INK, sw=6.8, pid=f"petala_contorno_{idx}"))
    for idx, p in enumerate(petals):
        col_els.append(svg_el(p, fill=mp.C_WHITE, pid=f"petala_{idx}"))
    col_els.append(svg_el(core, fill=mp.C_WHITE, pid="miolo_base"))
    for idx, nt in enumerate(notches):
        col_els.append(svg_el(nt, stroke=mp.C_INK, sw=1.7, pid=f"divisoria_{idx}"))
    col_els.append(svg_el(star, fill=mp.C_GOLD, pid="miolo_estrela"))

    svg_col = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" {vb}>\n'
        f'  <title>Mandu — Icone Flor Mandacaru (Colorida)</title>\n'
        f'  <g id="icone_flor_colorida">\n'
        + "\n".join(col_els) + "\n  </g>\n</svg>\n"
    )
    with open(os.path.join(ICONES_DIR, "icone_flor_colorida.svg"), "w", encoding="utf-8") as f:
        f.write(svg_col)

    # 1b & 1c. Monocromaticos P&B (Preto para fundo claro / Branco para botao verde Kaktu)
    for fname, ink, bg_fill, title in [
        ("icone_flor_pb_preto.svg", "#111617", "#FFFFFF", "Flor Mandacaru (Preto e Branco)"),
        ("icone_flor_pb_branco.svg", "#FFFFFF", "#0E5C53", "Flor Mandacaru (Branco para Botao Escuro)"),
    ]:
        # Para versao 100% monocromatica transparente real (sem quadrado de fundo):
        # Usamos mascara SVG para recortar o interior das petalas e manter a estrela solida na mesma cor!
        mask_id = "recorte_flor_" + ("p" if "preto" in fname else "b")
        mask_petals = "\n".join(svg_el(p, fill="#000000") for p in petals)
        outer_strokes = "\n".join(svg_el(p, fill="none", stroke=ink, sw=7.0) for p in petals)
        notch_strokes = "\n".join(svg_el(nt, fill="none", stroke=ink, sw=2.0) for nt in notches)
        svg_mono = (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" {vb}>\n'
            f'  <title>Mandu — {title}</title>\n'
            f'  <defs>\n'
            f'    <mask id="{mask_id}">\n'
            f'      <rect x="0" y="0" width="128" height="128" fill="#FFFFFF" />\n'
            f'{mask_petals}\n'
            f'    </mask>\n'
            f'  </defs>\n'
            f'  <g id="icone_flor_monocromatica">\n'
            f'    <g id="contorno_petalas" mask="url(#{mask_id})">\n'
            f'{outer_strokes}\n'
            f'    </g>\n'
            f'    <g id="divisorias">\n'
            f'{notch_strokes}\n'
            f'    </g>\n'
            f'    <g id="miolo_estrela">\n'
            f'{svg_el(star, fill=ink, pid="estrela")}\n'
            f'    </g>\n'
            f'  </g>\n'
            f'</svg>\n'
        )
        with open(os.path.join(ICONES_DIR, fname), "w", encoding="utf-8") as f:
            f.write(svg_mono)

    print("  [OK] icones/icone_flor_colorida.svg, icone_flor_pb_preto.svg, icone_flor_pb_branco.svg")


# ==============================================================================
# 2. AVATAR ANONIMO — SORRISO COM PISCADA DE FRENTE (Paths separados por elemento!)
# ==============================================================================
def build_avatar_svgs():
    # Reutiliza exatamente as curvas oficiais do rig + rosto piscando de frente (olho esq aberto + olho dir piscando ^ + risada aberta!)
    petals, core, notches, star = flower_geometry_paths(cx=300.0, cy=121.0)

    # Cacto, espinhos, vaso, borda, bracos, pernas (mesma geometria limpa do rig oficial!)
    pot_soil_rim = mp.ellipse_path(254, 248, 93.5, 14.0)
    pot_soil = mp.ellipse_path(254, 250, 86.0, 11.0)
    pot_body = mp.path_from_cubics((172, 282), [
        ((210, 290), (298, 290), (336, 282)),
        ((328, 324), (320, 362), (313, 388)),
        ((309, 404), (199, 404), (195, 388)),
        ((188, 362), (180, 324), (172, 282)),
    ], True)
    pot_body_hi = mp.path_from_cubics((194, 304), [
        ((199, 302), (205, 305), (206, 311)), ((209, 334), (213, 358), (215, 376)),
        ((216, 383), (206, 385), (204, 378)), ((201, 360), (196, 336), (192, 312)),
        ((191, 307), (192, 305), (194, 304)),
    ], True)
    pot_body_sh = mp.path_from_cubics((316, 286), [
        ((323, 285), (330, 284), (334, 284)), ((326, 324), (318, 362), (311, 387)),
        ((308, 396), (298, 398), (292, 397)), ((302, 364), (310, 326), (316, 286)),
    ], True)
    pot_rim = mp.path_from_cubics((162, 248), [
        ((194, 260), (314, 260), (346, 248)), ((349, 250), (347, 272), (344, 282)),
        ((343, 286), (339, 288), (332, 289)), ((290, 296), (218, 296), (176, 289)),
        ((169, 288), (165, 286), (164, 282)), ((161, 272), (159, 250), (162, 248)),
    ], True)
    pot_rim_hi_l = mp.path_from_cubics((174, 260), [
        ((178, 259), (183, 260), (184, 264)), ((185, 270), (185, 276), (184, 281)),
        ((183, 285), (176, 285), (175, 281)), ((174, 276), (173, 268), (174, 260)),
    ], True)
    pot_rim_hi_r = mp.poly_path([(304, 258), (320, 256), (308, 289), (292, 291)], True)

    c_left = mp.path_from_cubics((194, 236), [
        ((150, 234), (120, 204), (118, 162)), ((116, 134), (138, 126), (152, 138)),
        ((164, 148), (165, 174), (184, 192)), ((188, 208), (192, 224), (194, 236)),
    ], True)
    cl_r1 = mp.path_from_cubics((135, 135), [((126, 164), (138, 208), (188, 224))], False)
    cl_r2 = mp.path_from_cubics((147, 138), [((142, 164), (156, 196), (188, 210))], False)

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
    c_right = mp.path_from_cubics((291, 148), [
        ((284, 174), (288, 194), (308, 197)), ((352, 202), (394, 170), (396, 114)),
        ((398, 78), (378, 66), (358, 74)), ((340, 82), (336, 104), (324, 122)),
        ((314, 136), (302, 142), (291, 148)),
    ], True)
    cr_r1 = mp.path_from_cubics((366, 73), [((366, 116), (352, 158), (291, 166))], False)
    cr_r2 = mp.path_from_cubics((380, 77), [((384, 126), (366, 174), (296, 182))], False)

    spines = [
        mp.thorn_path(138, 214, 145, 9.0, 2.7), mp.thorn_path(120, 184, 168, 9.0, 2.7),
        mp.thorn_path(117, 155, 192, 9.0, 2.7), mp.thorn_path(138, 131, -95, 9.0, 2.7),
        mp.thorn_path(174, 114, 195, 9.5, 2.8), mp.thorn_path(188, 84, -145, 9.5, 2.8),
        mp.thorn_path(212, 62, -120, 9.5, 2.8), mp.thorn_path(248, 50, -90, 9.5, 2.8),
        mp.thorn_path(284, 56, -65, 9.5, 2.8),  mp.thorn_path(307, 72, -45, 9.5, 2.8),
        mp.thorn_path(368, 71, -85, 9.5, 2.8),  mp.thorn_path(391, 88, -32, 9.5, 2.8),
        mp.thorn_path(396, 120, 4, 9.5, 2.8),   mp.thorn_path(384, 156, 30, 9.5, 2.8),
        mp.thorn_path(358, 184, 58, 9.5, 2.8),  mp.thorn_path(320, 212, 10, 9.0, 2.7),
    ]

    # Rosto: sorriso aberto fofo + piscada simpatica de frente!
    eye_l = mp.ellipse_path(226, 328, 11.4, 11.4)
    eye_l_shine = mp.ellipse_path(229.5, 324.2, 3.3, 3.3)
    eye_r_wink = mp.path_from_cubics((270, 330), [((274, 318), (290, 318), (294, 330))], False)
    mouth_open = mp.path_from_cubics((238, 343), [
        ((247, 342), (261, 342), (270, 343)),
        ((270, 362), (238, 362), (238, 343)),
    ], True)
    mouth_tongue = mp.path_from_cubics((245, 355), [
        ((251, 351), (257, 351), (263, 355)),
        ((258, 360), (250, 360), (245, 355)),
    ], True)

    # Membros (para versao corpo inteiro)
    leg_l = mp.path_from_cubics((233, 395), [((233, 412), (235, 426), (235, 442))], False)
    foot_l = mp.ellipse_path(223, 446, 19.5, 9.5)
    leg_r = mp.path_from_cubics((279, 395), [((279, 412), (277, 426), (277, 442))], False)
    foot_r = mp.ellipse_path(290, 446, 19.5, 9.5)
    arm_l = mp.path_from_cubics((178, 326), [((162, 336), (154, 356), (154, 378))], False)
    hl_p = mp.ellipse_path(150, 388, 10.0, 14.0, 12)
    hl_t = mp.ellipse_path(160, 387, 4.6, 8.0, -22)
    arm_r = mp.path_from_cubics((328, 326), [((351, 340), (356, 356), (346, 368)), ((338, 376), (326, 376), (316, 374))], False)

    def make_body_groups(include_limbs):
        groups = []
        if include_limbs:
            groups.append('    <g id="perna_esq">\n' + svg_el(leg_l, stroke=mp.C_INK, sw=6.2) + "\n" + svg_el(foot_l, fill=mp.C_INK) + "\n    </g>")
            groups.append('    <g id="perna_dir">\n' + svg_el(leg_r, stroke=mp.C_INK, sw=6.2) + "\n" + svg_el(foot_r, fill=mp.C_INK) + "\n    </g>")
            groups.append('    <g id="braco_esq">\n' + svg_el(arm_l, stroke=mp.C_INK, sw=6.0) + "\n" + svg_el(hl_p, fill=mp.C_INK) + "\n" + svg_el(hl_t, fill=mp.C_INK) + "\n    </g>")
            groups.append('    <g id="braco_dir">\n' + svg_el(arm_r, stroke=mp.C_INK, sw=6.0) + "\n    </g>")

        groups.append('    <g id="vaso">\n' + "\n".join([
            svg_el(pot_soil_rim, fill=mp.C_POT, stroke=mp.C_INK, sw=5.0),
            svg_el(pot_soil, fill=mp.C_SOIL),
            svg_el(pot_body, fill=mp.C_POT, stroke=mp.C_INK, sw=5.0),
            svg_el(pot_body_sh, fill=mp.C_POT_SH),
            svg_el(pot_body_hi, fill=mp.C_POT_HI, opacity=0.85),
            svg_el(pot_body, stroke=mp.C_INK, sw=5.0),
        ]) + "\n    </g>")

        groups.append('    <g id="cacto">\n      <g id="espinhos">\n' +
            "\n".join(svg_el(sp, fill=mp.C_INK) for sp in spines) +
            '\n      </g>\n      <g id="cacto_braco_esq">\n' +
            "\n".join([svg_el(c_left, fill=mp.C_TEAL, stroke=mp.C_INK, sw=5.0), svg_el(cl_r1, stroke=mp.C_RIB, sw=3.2), svg_el(cl_r2, stroke=mp.C_RIB, sw=3.2), svg_el(c_left, stroke=mp.C_INK, sw=5.0)]) +
            '\n      </g>\n      <g id="cacto_corpo">\n' +
            "\n".join([svg_el(c_body, fill=mp.C_TEAL, stroke=mp.C_INK, sw=5.0), *[svg_el(r, stroke=mp.C_RIB, sw=3.2) for r in ribs], svg_el(c_body, stroke=mp.C_INK, sw=5.0)]) +
            '\n      </g>\n      <g id="cacto_braco_dir">\n' +
            "\n".join([svg_el(c_right, fill=mp.C_TEAL, stroke=mp.C_INK, sw=5.0), svg_el(cr_r1, stroke=mp.C_RIB, sw=3.2), svg_el(cr_r2, stroke=mp.C_RIB, sw=3.2), svg_el(c_right, stroke=mp.C_INK, sw=5.0)]) +
            '\n      </g>\n    </g>')

        groups.append('    <g id="vaso_borda">\n' + "\n".join([
            svg_el(pot_rim, fill=mp.C_POT, stroke=mp.C_INK, sw=5.0),
            svg_el(pot_rim_hi_l, fill=mp.C_POT_HI, opacity=0.85),
            svg_el(pot_rim_hi_r, fill=mp.C_POT_HI, opacity=0.55),
            svg_el(pot_rim, stroke=mp.C_INK, sw=5.0),
        ]) + "\n    </g>")

        groups.append('    <g id="rosto">\n      <g id="olho_esq">\n' +
            svg_el(eye_l, fill=mp.C_INK) + "\n" + svg_el(eye_l_shine, fill=mp.C_WHITE) +
            '\n      </g>\n      <g id="olho_dir_piscando">\n' +
            svg_el(eye_r_wink, stroke=mp.C_INK, sw=5.0) +
            '\n      </g>\n      <g id="boca">\n' +
            svg_el(mouth_open, fill=mp.C_INK) + "\n" + svg_el(mouth_tongue, fill=mp.C_CORAL) +
            '\n      </g>\n    </g>')

        groups.append('    <g id="flor">\n' + "\n".join([
            *[svg_el(p, stroke=mp.C_INK, sw=6.0) for p in petals],
            *[svg_el(p, fill=mp.C_WHITE) for p in petals],
            svg_el(core, fill=mp.C_WHITE),
            *[svg_el(nt, stroke=mp.C_INK, sw=1.5) for nt in notches],
            svg_el(star, fill=mp.C_GOLD),
        ]) + "\n    </g>")
        return "\n".join(groups)

    # 2a. Busto para avatar redondo (enquadrado bem no cacto + vaso, com circulo suave editavel!)
    svg_busto = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="56 20 400 400" width="512" height="512">\n'
        '  <title>Mandu — Avatar Anonimo (Sorriso com Piscada — Busto)</title>\n'
        '  <g id="fundo_avatar">\n'
        '    <circle cx="256" cy="220" r="196" fill="#E6F4F2" />\n'
        '  </g>\n'
        '  <g id="mascote_mandu_piscada">\n'
        + make_body_groups(include_limbs=False) +
        '\n  </g>\n</svg>\n'
    )
    with open(os.path.join(ICONES_DIR, "avatar_mandu_piscada_busto.svg"), "w", encoding="utf-8") as f:
        f.write(svg_busto)

    # 2b. Corpo inteiro transparente (paths separados)
    svg_full = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">\n'
        '  <title>Mandu — Avatar Anonimo (Sorriso com Piscada — Corpo Inteiro)</title>\n'
        '  <g id="mascote_mandu_piscada">\n'
        + make_body_groups(include_limbs=True) +
        '\n  </g>\n</svg>\n'
    )
    with open(os.path.join(ICONES_DIR, "avatar_mandu_piscada_completo.svg"), "w", encoding="utf-8") as f:
        f.write(svg_full)

    print("  [OK] icones/avatar_mandu_piscada_busto.svg, avatar_mandu_piscada_completo.svg")


# ==============================================================================
# 3. SPLASHSCREEN DA KAKTU (Lottie .json — SEM ROSTO, vaso -> cacto -> flor, loop!)
# ==============================================================================
def build_splashscreen_lottie():
    op = 120  # 4.0s a 30 fps (loop infinito perfeito!)
    flower_map = mp.load_flower_catalog(REPO_ROOT)
    flor_shapes = flower_map["mandacaru_original"]

    # Separamos o cacto em tronco central + braco esq + braco dir (com seus espinhos)
    # para brotar organicamente em sequencia: vaso -> tronco -> bracinhos -> flor!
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
    sp_body = [
        mp.thorn_path(174, 114, 195, 9.5, 2.8), mp.thorn_path(188, 84, -145, 9.5, 2.8),
        mp.thorn_path(212, 62, -120, 9.5, 2.8), mp.thorn_path(248, 50, -90, 9.5, 2.8),
        mp.thorn_path(284, 56, -65, 9.5, 2.8),  mp.thorn_path(307, 72, -45, 9.5, 2.8),
        mp.thorn_path(320, 212, 10, 9.0, 2.7),
    ]
    sh_body = [mp.shape_fill(s, mp.C_INK, nm=f"sb{i}") for i, s in enumerate(sp_body)] + [
        mp.shape_fill(c_body, mp.C_TEAL, nm="cb"),
        *[mp.shape_stroke(r, mp.C_RIB, 3.2, nm=f"rb{i}") for i, r in enumerate(ribs)],
        mp.shape_stroke(c_body, mp.C_INK, 5.0, nm="cbs"),
    ]

    c_left = mp.path_from_cubics((194, 236), [
        ((150, 234), (120, 204), (118, 162)), ((116, 134), (138, 126), (152, 138)),
        ((164, 148), (165, 174), (184, 192)), ((188, 208), (192, 224), (194, 236)),
    ], True)
    sp_left = [
        mp.thorn_path(138, 214, 145, 9.0, 2.7), mp.thorn_path(120, 184, 168, 9.0, 2.7),
        mp.thorn_path(117, 155, 192, 9.0, 2.7), mp.thorn_path(138, 131, -95, 9.0, 2.7),
    ]
    sh_left = [mp.shape_fill(s, mp.C_INK, nm=f"sl{i}") for i, s in enumerate(sp_left)] + [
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
    sp_right = [
        mp.thorn_path(368, 71, -85, 9.5, 2.8), mp.thorn_path(391, 88, -32, 9.5, 2.8),
        mp.thorn_path(396, 120, 4, 9.5, 2.8),  mp.thorn_path(384, 156, 30, 9.5, 2.8),
        mp.thorn_path(358, 184, 58, 9.5, 2.8),
    ]
    sh_right = [mp.shape_fill(s, mp.C_INK, nm=f"sr{i}") for i, s in enumerate(sp_right)] + [
        mp.shape_fill(c_right, mp.C_TEAL, nm="cr"),
        mp.shape_stroke(mp.path_from_cubics((366, 73), [((366, 116), (352, 158), (291, 166))], False), mp.C_RIB, 3.2, nm="cr1"),
        mp.shape_stroke(mp.path_from_cubics((380, 77), [((384, 126), (366, 174), (296, 182))], False), mp.C_RIB, 3.2, nm="cr2"),
        mp.shape_stroke(c_right, mp.C_INK, 5.0, nm="crs"),
    ]

    # Centralizamos o vaso um pouquinho mais para baixo (y+28) ja que nao tem perninhas!
    root_ctrl = mp.make_null(100, "root_ctrl", op, anchor=(254, 404), pos=[254, 430], scale=mp.kf_vec([
        (0, [0, 0]), (14, [107, 94]), (20, [98, 102]), (24, [100, 100]),
        (106, [100, 100]), (111, [106, 95]), (120, [0, 0]),
    ]))

    # Tronco central brota da terra (pivo 254, 250 -> nunca vaza por baixo do vaso!)
    body_scale = mp.kf_vec([
        (0, [25, 0]), (20, [25, 0]), (36, [95, 108]), (43, [103, 97]), (48, [100, 100]),
        (98, [100, 100]), (102, [104, 96]), (112, [25, 0]), (120, [25, 0]),
    ])
    body_opa = mp.kf_1d([(0, 0), (19, 0), (22, 100), (110, 100), (112, 0), (120, 0)])

    # Bracinhos desabrocham em sequencia
    left_scale = mp.kf_vec([
        (0, [0, 0]), (32, [0, 0]), (45, [108, 108]), (51, [100, 100]),
        (95, [100, 100]), (105, [0, 0]), (120, [0, 0]),
    ])
    right_scale = mp.kf_vec([
        (0, [0, 0]), (38, [0, 0]), (51, [108, 108]), (57, [100, 100]),
        (94, [100, 100]), (104, [0, 0]), (120, [0, 0]),
    ])

    # Flor Mandacaru desabrocha no auge e segura o protagonismo!
    flor_scale = mp.kf_vec([
        (0, [0, 0]), (52, [0, 0]), (66, [116, 116]), (73, [96, 96]), (78, [100, 100]),
        (88, [103, 103]), (94, [100, 100]), (103, [0, 0]), (120, [0, 0]),
    ])
    flor_rot = mp.kf_1d([
        (0, -35), (52, -35), (67, 8), (74, 0), (86, 4), (94, 0), (103, -25), (120, -35),
    ])

    # Dois brilhos sutis quando a flor abre
    sp1_sc = mp.kf_vec([(0, [0, 0]), (62, [0, 0]), (72, [110, 110]), (84, [0, 0]), (120, [0, 0])])
    sp2_sc = mp.kf_vec([(0, [0, 0]), (66, [0, 0]), (76, [95, 95]), (88, [0, 0]), (120, [0, 0])])
    sp1 = mp.make_layer(20, "brilho_1", op, [mp.shape_fill(mp.star4_path(346, 86, 11.0, 3.6), mp.C_GOLD, nm="s1")], anchor=(346, 86), scale=sp1_sc, parent=100)
    sp2 = mp.make_layer(21, "brilho_2", op, [mp.shape_fill(mp.star4_path(358, 148, 8.0, 2.7), mp.C_GOLD, nm="s2")], anchor=(358, 148), scale=sp2_sc, parent=100)

    # Sombra no chao acompanha a entrada e saida do vaso
    sh_shadow = [mp.shape_fill(mp.ellipse_path(254, 434, 82, 13), mp.C_INK, opacity=12, nm="sombra")]
    shadow_sc = mp.kf_vec([(0, [0, 0]), (16, [104, 100]), (24, [100, 100]), (106, [100, 100]), (120, [0, 0])])

    layers = [
        sp1, sp2,
        mp.make_layer(10, "flor", op, flor_shapes, anchor=mp.DAISY_ANCHOR, scale=flor_scale, rot=flor_rot, parent=100, already_lottie_order=True),
        mp.make_layer(7, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=100),
        mp.make_layer(6, "cacto_braco_dir", op, sh_right, anchor=(296, 174), scale=right_scale, parent=100),
        mp.make_layer(5, "cacto_corpo", op, sh_body, anchor=(254, 250), scale=body_scale, opacity=body_opa, parent=100),
        mp.make_layer(4, "cacto_braco_esq", op, sh_left, anchor=(190, 212), scale=left_scale, parent=100),
        mp.make_layer(3, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=100),
        mp.make_layer(99, "sombra_chao", op, sh_shadow, anchor=(254, 434), scale=shadow_sc),
        root_ctrl,
    ]

    doc = mp.build_lottie_doc("kaktu_splashscreen", op, layers)
    assert doc["assets"] == []
    assert any(l.get("nm") == "flor" for l in doc["layers"])
    with open(SPLASH_OUT, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    print(f"  [OK] lottie/interacoes/kaktu_splashscreen.json ({os.path.getsize(SPLASH_OUT)/1024:.1f} KB)")
    return doc


# ==============================================================================
# 4. PREVIA HTML DO BLOCO 1 (Conferencia visual no seu navegador — 0 tokens!)
# ==============================================================================
def build_preview(splash_doc):
    def read_txt(p):
        with open(p, "r", encoding="utf-8") as f: return f.read()

    f_col = read_txt(os.path.join(ICONES_DIR, "icone_flor_colorida.svg"))
    f_pb_p = read_txt(os.path.join(ICONES_DIR, "icone_flor_pb_preto.svg"))
    f_pb_b = read_txt(os.path.join(ICONES_DIR, "icone_flor_pb_branco.svg"))
    av_busto = read_txt(os.path.join(ICONES_DIR, "avatar_mandu_piscada_busto.svg"))
    av_full = read_txt(os.path.join(ICONES_DIR, "avatar_mandu_piscada_completo.svg"))
    skins = json.loads(read_txt(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json")))["skins"]

    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<title>Bloco 1 — Icones + Avatar + Splashscreen (Mandu)</title>
<style>
  body{{font-family:"Segoe UI",sans-serif;background:#F4F8F7;color:#142220;margin:0;padding:28px;}}
  .wrap{{max-width:1100px;margin:0 auto;}}
  h1{{margin:0 0 6px;font-size:24px;}} .sub{{color:#546966;margin:0 0 24px;font-size:14px;}}
  h2{{font-size:17px;margin:26px 0 12px;}}
  .row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;}}
  .card{{background:#fff;border:1.5px solid #DCE5E3;border-radius:18px;padding:18px;display:flex;flex-direction:column;align-items:center;text-align:center;}}
  .lbl{{font-weight:800;font-size:14px;margin-top:12px;}} .desc{{font-size:12px;color:#546966;margin-top:4px;}}
  .fab{{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(14,92,83,.25);}}
  .fab svg{{width:42px;height:42px;}}
  .icon-box svg{{width:92px;height:92px;}}
  .avatar-circ{{width:160px;height:160px;border-radius:50%;overflow:hidden;border:3px solid #529E96;}}
  .avatar-circ svg{{width:100%;height:100%;}}
  .avatar-full svg{{width:165px;height:165px;}}
  .splash-wrap{{display:grid;grid-template-columns:300px 1fr;gap:24px;align-items:center;background:#fff;border:1.5px solid #DCE5E3;border-radius:20px;padding:22px;}}
  #splash{{width:280px;height:280px;border-radius:16px;border:1px solid #DCE5E3;background:#fff;}}
  #splash.dark{{background:#141E1D;}}
  button{{border:1.5px solid #DCE5E3;background:#fff;padding:7px 12px;border-radius:99px;font-weight:700;font-size:12.5px;cursor:pointer;margin:4px 4px 0 0;}}
  button.active{{background:#0E5C53;color:#fff;border-color:#0E5C53;}}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
</head><body><div class="wrap">
  <h1>🌵 Bloco 1 — Ícones, Avatar Anônimo e Splashscreen</h1>
  <p class="sub">Briefing Marco &amp; Julia · Vetores limpos em camadas · Gerado 100% no seu PC</p>

  <h2>1. Ícone da Flor do Mandacaru (Botão Flutuante Global)</h2>
  <div class="row">
    <div class="card"><div class="icon-box">{f_col}</div><div class="lbl">Flor Colorida</div><div class="desc">icone_flor_colorida.svg</div></div>
    <div class="card"><div class="icon-box">{f_pb_p}</div><div class="lbl">P&amp;B (Fundo Claro)</div><div class="desc">icone_flor_pb_preto.svg</div></div>
    <div class="card" style="background:#0E5C53;color:#fff;"><div class="icon-box">{f_pb_b}</div><div class="lbl">P&amp;B (Fundo Escuro/Verde)</div><div class="desc" style="color:#B8E0DB;">icone_flor_pb_branco.svg</div></div>
    <div class="card">
      <div style="display:flex;gap:14px;align-items:center;height:92px;">
        <div class="fab" style="background:#0E5C53;">{f_col}</div>
        <div class="fab" style="background:#0E5C53;">{f_pb_b}</div>
      </div>
      <div class="lbl">Simulação Botão Flutuante (64px)</div>
      <div class="desc">Leitura nítida em tamanho real de app</div>
    </div>
  </div>

  <h2>2. Avatar Anônimo — Sorriso com Piscada de Frente (SVG em camadas)</h2>
  <div class="row">
    <div class="card"><div class="avatar-circ">{av_busto}</div><div class="lbl">Opção A — Busto Redondo</div><div class="desc">avatar_mandu_piscada_busto.svg (ideal p/ foto de perfil)</div></div>
    <div class="card"><div class="avatar-full">{av_full}</div><div class="lbl">Opção B — Corpo Inteiro</div><div class="desc">avatar_mandu_piscada_completo.svg (fundo transparente)</div></div>
  </div>

  <h2>3. Splashscreen da Kaktu (Lottie .json — sem rosto, loop infinito)</h2>
  <div class="splash-wrap">
    <div id="splash"></div>
    <div>
      <div class="lbl" style="font-size:18px;margin-top:0;">kaktu_splashscreen.json</div>
      <p class="desc" style="font-size:13.5px;margin:8px 0 14px;">Vaso → Cacto brotando da terra → Flor desabrochando → Loop infinito (4,0s, 30 fps, transparente, camada <code>flor</code> modular).</p>
      <div><button onclick="document.getElementById('splash').classList.toggle('dark')">🌙 Alternar Fundo Claro/Escuro</button></div>
      <div style="margin-top:12px;"><strong style="font-size:13px;">🌼 Testar Flor Modular no Splash:</strong><br><span id="pills"></span></div>
    </div>
  </div>
</div>
<script>
const SPLASH = {json.dumps(splash_doc, separators=(",", ":"))};
const SKINS = {json.dumps(skins, separators=(",", ":"))};
let anim = null, sid = "mandacaru_original";
function loadSplash() {{
  if (anim) anim.destroy();
  const data = JSON.parse(JSON.stringify(SPLASH));
  const sk = SKINS.find(s => s.id === sid) || SKINS[0];
  const fl = data.layers.find(l => l.nm === "flor");
  if (fl) fl.shapes = JSON.parse(JSON.stringify(sk.shapes));
  anim = lottie.loadAnimation({{ container: document.getElementById("splash"), renderer: "svg", loop: true, autoplay: true, animationData: data }});
}}
function renderPills() {{
  const box = document.getElementById("pills"); box.innerHTML = "";
  SKINS.forEach(s => {{
    const b = document.createElement("button");
    b.textContent = s.emoji + " " + s.name;
    b.className = s.id === sid ? "active" : "";
    b.onclick = () => {{ sid = s.id; renderPills(); loadSplash(); }};
    box.appendChild(b);
  }});
}}
renderPills(); loadSplash();
</script></body></html>"""
    with open(PREVIEW_OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_bloco1.html")


if __name__ == "__main__":
    print("=== GERANDO BLOCO 1 (Icones + Avatar + Splashscreen) ===")
    build_flower_icons()
    build_avatar_svgs()
    splash_doc = build_splashscreen_lottie()
    build_preview(splash_doc)
    print("\nTudo pronto! Abra fabrica/preview_bloco1.html no navegador.")
