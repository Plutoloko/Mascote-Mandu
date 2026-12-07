"""
Bloco 1 (Revisao Caipora / Marco & Julia) — 100% Python stdlib (zero dependencias, zero tokens!).
Gera:
  1. icones/icone_flor_colorida.svg            (Flor Mandacaru colorida, 100% transparente, sem fundo)
  2. icones/icone_flor_contorno.svg            (APENAS contorno puro: fill="none", stroke="currentColor", viewBox 0 0 24 24, sem mascara)
  3. lottie/interacoes/kaktu_splashscreen.json (Splashscreen fiel a ideia original: halo pessego + vaso -> cacto -> flor, sem rosto, loop infinito)
  4. fabrica/preview_bloco1.html               (Previa com teste ao vivo de cor/espessura do contorno + Splashscreen em 2 fundos lado a lado!)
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

# Remove arquivos antigos do Bloco 1 que nao sao mais necessarios
for old in [
    "icone_flor_pb_preto.svg",
    "icone_flor_pb_branco.svg",
    "avatar_mandu_piscada_busto.svg",
    "avatar_mandu_piscada_completo.svg",
]:
    p = os.path.join(ICONES_DIR, old)
    if os.path.exists(p):
        os.remove(p)
        print(f"  [DEL] icones/{old}")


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

def svg_el(bp, fill="none", stroke="none", sw=0.0, pid=None):
    attrs = []
    if pid: attrs.append(f'id="{pid}"')
    attrs.append(f'd="{bezier_to_d(bp)}"')
    attrs.append(f'fill="{fill}"')
    if stroke != "none" and sw > 0:
        attrs.append(f'stroke="{stroke}"')
        attrs.append(f'stroke-width="{sw:.2f}"')
        attrs.append('stroke-linecap="round"')
        attrs.append('stroke-linejoin="round"')
    return f'    <path {" ".join(attrs)} />'


# ==============================================================================
# 1. ICONE FLOR COLORIDA (transparente, sem fundo)
# ==============================================================================
def build_icon_colorida():
    cx, cy = 64.0, 64.0
    n_petals, start_deg = 10, -96.0
    r_mid, rx, ry = 25.8, 18.2, 8.9
    petals = []
    for k in range(n_petals):
        ang = start_deg + k * (360.0 / n_petals)
        rad = math.radians(ang)
        petals.append(mp.ellipse_path(cx + math.cos(rad) * r_mid, cy + math.sin(rad) * r_mid, rx, ry, rot_deg=ang))
    core = mp.ellipse_path(cx, cy, r_mid * 0.72, r_mid * 0.72)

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

    pts = []
    step = 360.0 / (n_petals * 2)
    for k in range(n_petals * 2):
        ang = math.radians(start_deg + k * step)
        r = 25.2 if k % 2 == 0 else 16.6
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    star = mp.poly_path(pts, closed=True)

    els = []
    for idx, p in enumerate(petals): els.append(svg_el(p, stroke=mp.C_INK, sw=6.4, pid=f"contorno_{idx}"))
    for idx, p in enumerate(petals): els.append(svg_el(p, fill=mp.C_WHITE, pid=f"petala_{idx}"))
    els.append(svg_el(core, fill=mp.C_WHITE, pid="miolo_base"))
    for idx, nt in enumerate(notches): els.append(svg_el(nt, stroke=mp.C_INK, sw=1.6, pid=f"divisoria_{idx}"))
    els.append(svg_el(star, fill=mp.C_GOLD, pid="miolo_estrela"))

    svg = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="12 12 104 104" width="128" height="128">\n'
        '  <title>Mandu — Icone Flor Mandacaru (Colorida)</title>\n'
        '  <g id="flor_colorida">\n'
        + "\n".join(els) + "\n  </g>\n</svg>\n"
    )
    out = os.path.join(ICONES_DIR, "icone_flor_colorida.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"  [OK] icones/icone_flor_colorida.svg ({os.path.getsize(out)/1024:.1f} KB)")
    return svg


# ==============================================================================
# 2. ICONE FLOR CONTORNO PURO (1 path continuo das petalas + 1 path da estrela)
#    Padrao frontend (Lucide/Heroicons): viewBox="0 0 24 24", fill="none",
#    stroke="currentColor", stroke-width="1.6" — SEM fundo, SEM mascara!
# ==============================================================================
def build_icon_contorno():
    cx, cy = 12.0, 12.0
    n_petals = 10
    start_deg = -96.0
    step_deg = 360.0 / n_petals
    r_val = 6.25     # vale entre petalas
    r_tip = 10.65    # ponta arredondada da petala
    r_shoulder = 9.55
    tip_handle = 1.95

    def pol(r, deg):
        rad = math.radians(deg)
        return (cx + math.cos(rad) * r, cy + math.sin(rad) * r)

    # Path unico continuo percorrendo todas as 10 petalas arredondadas (vale -> ponta -> vale)
    start_pt = pol(r_val, start_deg - step_deg * 0.5)
    segs = []
    for k in range(n_petals):
        ang = start_deg + k * step_deg
        rad = math.radians(ang)
        # Vetor perpendicular a direcao da petala (para ponta bem redondinha!)
        px, py = -math.sin(rad), math.cos(rad)
        tip = pol(r_tip, ang)
        v_next = pol(r_val, ang + step_deg * 0.5)

        c1_up = pol(r_shoulder, ang - 14.5)
        c2_up = (tip[0] - px * tip_handle, tip[1] - py * tip_handle)
        c1_dn = (tip[0] + px * tip_handle, tip[1] + py * tip_handle)
        c2_dn = pol(r_shoulder, ang + 14.5)

        segs.append((c1_up, c2_up, tip))
        segs.append((c1_dn, c2_dn, v_next))

    petals_outline = mp.path_from_cubics(start_pt, segs, closed=True)

    # Miolo estrelado de 10 pontas em contorno limpo (proporcional dentro do vale)
    star_pts = []
    star_step = 360.0 / (n_petals * 2)
    for k in range(n_petals * 2):
        ang = math.radians(start_deg + k * star_step)
        r = 4.55 if k % 2 == 0 else 2.95
        star_pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    star_outline = mp.poly_path(star_pts, closed=True)

    d_petals = bezier_to_d(petals_outline)
    d_star = bezier_to_d(star_outline)

    svg = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24"\n'
        '     fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">\n'
        '  <title>Mandu — Icone Flor Mandacaru (Contorno)</title>\n'
        f'  <path id="petalas_contorno" d="{d_petals}" />\n'
        f'  <path id="miolo_estrela" d="{d_star}" />\n'
        '</svg>\n'
    )
    out = os.path.join(ICONES_DIR, "icone_flor_contorno.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"  [OK] icones/icone_flor_contorno.svg ({os.path.getsize(out)/1024:.1f} KB)")
    return svg


# ==============================================================================
# 3. SPLASHSCREEN DA KAKTU (Ritmo, curvas spring e ordem EXATAS do splash original!)
#    Timing original (30 fps):
#      0 ->  20 : Vaso entra com spring bounce (i.y = 1.773)
#     30 ->  50 : Tronco do cacto brota da terra com spring bounce (i.y = 1.615)
#     49 ->  64 : Braco esquerdo do cacto surge com spring bounce (i.y = 1.461)
#     61 ->  76 : Braco direito do cacto surge com spring bounce (i.y = 1.461)
#     77 ->  92 : Flor Mandacaru surge com spring bounce (i.y = 1.461)
#     97 -> 112 : GRAND FINALE — Aura pessego (#FDCB8C) abre atras com spring bounce!
#    112 -> 136 : Pausa elegante exibindo a marca completa
#    136 -> 160 : Recolhimento suave reverso para LOOP INFINITO perfeito!
# ==============================================================================
def spring_pop_scale(t_in_0, t_in_1, t_out_0, t_out_1, op, overshoot_y=1.461, end_s=100):
    """Replica exatamente a curva spring elástica (overshoot) do splash original + fechamento suave p/ loop."""
    kfs = []
    if t_in_0 > 0:
        kfs.append({"t": 0, "s": [0, 0, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.667, 0.667, 0.667], "y": [1, 1, 1]}})
    kfs.extend([
        {"t": t_in_0, "s": [0, 0, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.373, 0.373, 0.667], "y": [overshoot_y, overshoot_y, 1]}},
        {"t": t_in_1, "s": [end_s, end_s, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.667, 0.667, 0.667], "y": [1, 1, 1]}},
        {"t": t_out_0, "s": [end_s, end_s, 100], "o": {"x": [0.55, 0.55, 0.55], "y": [0, 0, 0]}, "i": {"x": [0.85, 0.85, 0.85], "y": [1, 1, 1]}},
        {"t": t_out_1, "s": [0, 0, 100], "o": {"x": [0.333, 0.333, 0.333], "y": [0, 0, 0]}, "i": {"x": [0.667, 0.667, 0.667], "y": [1, 1, 1]}},
    ])
    if t_out_1 < op:
        kfs.append({"t": op, "s": [0, 0, 100]})
    else:
        # ultimo keyframe sem tangentes
        kfs[-1] = {"t": op, "s": [0, 0, 100]}
    return {"a": 1, "k": kfs}

def original_aura_bezier(cx=252.0, cy=224.0, sc=1.28):
    """Curva Bezier organica EXATA de 5 pontos extraida da camada 'background' do JSON original!"""
    orig_v = [[27.965, 137.299], [114.333, -46.865], [-47.161, -126.671], [-114.332, 54.37], [-62.239, 114.919]]
    orig_i = [[-35.148, 16.461], [20.745, 72.893], [57.842, -27.09], [-20.746, -72.894], [-18.413, -15.87]]
    orig_o = [[57.843, -27.094], [-20.745, -72.893], [-57.842, 27.095], [8.138, 28.597], [28.523, 24.582]]
    return {
        "v": [[round(cx + x * sc, 2), round(cy + y * sc, 2)] for x, y in orig_v],
        "i": [[round(x * sc, 2), round(y * sc, 2)] for x, y in orig_i],
        "o": [[round(x * sc, 2), round(y * sc, 2)] for x, y in orig_o],
        "c": True,
    }

def build_splashscreen_lottie():
    op = 160  # ~5.3s a 30 fps (0..136 identico ao original + 136..160 fechamento suave p/ loop infinito!)
    flower_map = mp.load_flower_catalog(REPO_ROOT)
    flor_shapes = flower_map["mandacaru_original"]

    # Tronco central do cacto (com espinhos)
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

    # Braco esquerdo do cacto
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

    # Braco direito do cacto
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

    # Controlador geral centralizado (escala fixa 90% p/ folga generosa no spring bounce sem nunca cortar!)
    stage_ctrl = mp.make_null(100, "stage_ctrl", op, anchor=(254, 404), pos=[254, 434], scale=[90, 90])

    # 1. Vaso (0 -> 20, spring i.y = 1.773 — exatamente como no original!)
    pot_scale = spring_pop_scale(0, 20, 148, 160, op, overshoot_y=1.773)
    pot_ctrl = mp.make_null(101, "pot_ctrl", op, anchor=(254, 340), scale=pot_scale, parent=100)

    # 2. Tronco central do cacto (30 -> 50, spring i.y = 1.615, ancora na linha da terra 254, 250!)
    body_scale = spring_pop_scale(30, 50, 144, 155, op, overshoot_y=1.615)
    # 3. Braco esquerdo (49 -> 64, spring i.y = 1.461)
    left_scale = spring_pop_scale(49, 64, 141, 151, op, overshoot_y=1.461)
    # 4. Braco direito (61 -> 76, spring i.y = 1.461)
    right_scale = spring_pop_scale(61, 76, 140, 150, op, overshoot_y=1.461)
    # 5. Flor Mandacaru (77 -> 92, spring i.y = 1.461)
    flor_scale = spring_pop_scale(77, 92, 137, 147, op, overshoot_y=1.461)
    # 6. GRAND FINALE — Curva Bezier organica EXATA do JSON original (#FDCB8C) abre atras (97 -> 112)!
    halo_organic = original_aura_bezier(cx=252.0, cy=224.0, sc=1.28)
    halo_scale = spring_pop_scale(97, 112, 134, 145, op, overshoot_y=1.461)
    halo_layer = mp.make_layer(98, "background", op, [mp.shape_fill(halo_organic, "#FDCB8C", nm="aura")], anchor=(252, 224), scale=halo_scale)

    # 7. Brilhinhos dourados saindo da flor no auge do finale (96 -> 132)!
    sp1_sc = spring_pop_scale(96, 106, 120, 128, op, overshoot_y=1.35, end_s=112)
    sp2_sc = spring_pop_scale(102, 112, 124, 132, op, overshoot_y=1.35, end_s=100)
    sp1 = mp.make_layer(20, "brilho_1", op, [mp.shape_fill(mp.star4_path(346, 86, 11.5, 3.8), mp.C_GOLD, nm="s1")], anchor=(346, 86), scale=sp1_sc, parent=100)
    sp2 = mp.make_layer(21, "brilho_2", op, [mp.shape_fill(mp.star4_path(358, 148, 8.5, 2.8), mp.C_GOLD, nm="s2")], anchor=(358, 148), scale=sp2_sc, parent=100)

    # Sombra discreta no chao acompanhando o vaso
    sh_shadow = [mp.shape_fill(mp.ellipse_path(254, 438, 82, 12), mp.C_INK, opacity=12, nm="sombra")]
    shadow_sc = spring_pop_scale(0, 20, 148, 160, op, overshoot_y=1.25)

    layers = [
        sp1, sp2,
        mp.make_layer(10, "flor", op, flor_shapes, anchor=mp.DAISY_ANCHOR, scale=flor_scale, parent=100, already_lottie_order=True),
        mp.make_layer(7, "vaso_borda", op, mp.shapes_pot_rim(), anchor=(254, 270), parent=101),
        mp.make_layer(6, "cacto_braco_dir", op, sh_right, anchor=(296, 174), scale=right_scale, parent=100),
        mp.make_layer(5, "cacto_corpo", op, sh_body, anchor=(254, 250), scale=body_scale, parent=100),
        mp.make_layer(4, "cacto_braco_esq", op, sh_left, anchor=(190, 212), scale=left_scale, parent=100),
        mp.make_layer(3, "vaso_corpo", op, mp.shapes_pot_body(), anchor=(254, 330), parent=101),
        halo_layer,
        mp.make_layer(99, "sombra_chao", op, sh_shadow, anchor=(254, 438), scale=shadow_sc),
        pot_ctrl,
        stage_ctrl,
    ]

    doc = mp.build_lottie_doc("kaktu_splashscreen", op, layers)
    assert doc["assets"] == []
    assert any(l.get("nm") == "flor" for l in doc["layers"])
    with open(SPLASH_OUT, "w", encoding="utf-8") as f:
        json.dump(doc, f, separators=(",", ":"), ensure_ascii=False)
    print(f"  [OK] lottie/interacoes/kaktu_splashscreen.json ({os.path.getsize(SPLASH_OUT)/1024:.1f} KB)")
    return doc


# ==============================================================================
# 4. PREVIA HTML ATUALIZADA:
#    - Os 2 icones da flor (sem fundo + teste interativo de cor & stroke-width!)
#    - Splashscreen com AMOSTRA EM DOIS FUNDOS DIFERENTES LADO A LADO!
# ==============================================================================
def build_preview(svg_col, svg_out, splash_doc):
    with open(os.path.join(REPO_ROOT, "rig", "skins", "flores_catalogo.json"), "r", encoding="utf-8") as f:
        skins = json.load(f)["skins"]

    # Versao inline do SVG de contorno para controle interativo de color e stroke-width no navegador!
    out_inline = svg_out.replace('<?xml version="1.0" encoding="UTF-8"?>\n', '').replace('<svg ', '<svg id="liveOutlineSvg" ')

    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bloco 1 (Revisado) — Ícones da Flor + Splashscreen Kaktu</title>
<style>
  *{{box-sizing:border-box;}}
  body{{font-family:"Segoe UI",sans-serif;background:#F4F8F7;color:#142220;margin:0;padding:28px 20px 56px;}}
  .wrap{{max-width:1060px;margin:0 auto;}}
  h1{{margin:0 0 6px;font-size:24px;font-weight:800;}}
  .sub{{color:#546966;margin:0 0 26px;font-size:14px;}}
  h2{{font-size:18px;margin:28px 0 12px;font-weight:800;}}
  .grid-2{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px;}}
  .card{{background:#fff;border:1.5px solid #DCE5E3;border-radius:20px;padding:22px;display:flex;flex-direction:column;align-items:center;text-align:center;}}
  .checker{{
    width:140px;height:140px;border-radius:18px;border:1px solid #DCE5E3;
    display:flex;align-items:center;justify-content:center;
    background-color:#F7FAF9;
    background-image:linear-gradient(45deg,#E2EAE8 25%,transparent 25%),linear-gradient(-45deg,#E2EAE8 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#E2EAE8 75%),linear-gradient(-45deg,transparent 75%,#E2EAE8 75%);
    background-size:16px 16px;background-position:0 0,0 8px,8px -8px,-8px 0;
  }}
  .checker svg{{width:92px;height:92px;}}
  #outlineStage{{
    width:140px;height:140px;border-radius:18px;border:1px solid #DCE5E3;
    display:flex;align-items:center;justify-content:center;transition:background .2s;
  }}
  #liveOutlineSvg{{width:92px;height:92px;color:#111617;transition:color .15s;}}
  .controls{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;margin-top:14px;padding-top:14px;border-top:1px solid #E8EFED;width:100%;font-size:12.5px;}}
  .dot-btn{{width:24px;height:24px;border-radius:50%;border:2px solid #DCE5E3;cursor:pointer;padding:0;}}
  .lbl{{font-weight:800;font-size:15px;margin-top:12px;}}
  .desc{{font-size:12.5px;color:#546966;margin-top:4px;line-height:1.45;}}
  code{{background:#EBF3F1;padding:2px 6px;border-radius:6px;font-size:11.5px;}}
  .splash-card{{background:#fff;border:1.5px solid #DCE5E3;border-radius:22px;padding:22px;}}
  .dual-stage{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px;margin-top:14px;}}
  .stage-panel{{border-radius:20px;padding:18px;display:flex;flex-direction:column;align-items:center;}}
  .stage-kaktu{{background:#00CA9D;color:#FFFFFF;}}
  .stage-light{{background:#FFFFFF;border:1.5px solid #DCE5E3;color:#142220;}}
  .stage-dark{{background:#141E1D;border:1.5px solid #2A3A38;color:#EEF5F4;}}
  .lottie-box{{width:270px;height:270px;}}
  .badge{{font-size:12px;font-weight:800;padding:4px 12px;border-radius:99px;background:rgba(0,0,0,0.14);margin-bottom:8px;}}
  .stage-light .badge{{background:#E6F4F2;color:#0E5C53;}}
  .bar{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:16px;padding-top:14px;border-top:1px solid #E8EFED;}}
  button.pill{{border:1.5px solid #DCE5E3;background:#fff;padding:6px 12px;border-radius:99px;font-weight:700;font-size:12px;cursor:pointer;}}
  button.pill.active{{background:#0E5C53;color:#fff;border-color:#0E5C53;}}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
</head><body><div class="wrap">
  <h1>🌵 Bloco 1 (Revisado) — Ícones da Flor &amp; Splashscreen</h1>
  <p class="sub">Ícones 100% sem fundo + controle real de cor e espessura no frontend + Splashscreen fiel à identidade original</p>

  <h2>1. Ícones SVG da Flor do Mandacaru (2 arquivos — SEM fundo)</h2>
  <div class="grid-2">
    <div class="card">
      <div class="checker">{svg_col}</div>
      <div class="lbl">Flor Colorida (Sem fundo)</div>
      <div class="desc"><code>icones/icone_flor_colorida.svg</code><br>A própria flor Mandacaru vetorial sobre fundo 100% transparente.</div>
    </div>

    <div class="card">
      <div id="outlineStage" class="checker">{out_inline}</div>
      <div class="lbl">Flor Contorno Puro (Sem fundo, sem preenchimento)</div>
      <div class="desc"><code>icones/icone_flor_contorno.svg</code> · <code>fill="none"</code> · <code>stroke="currentColor"</code><br>Teste abaixo o controle real de cor e grossura do traço no frontend:</div>
      <div class="controls">
        <span><strong>Cor:</strong></span>
        <button class="dot-btn" style="background:#111617;" title="Preto" onclick="setStrokeColor('#111617', false)"></button>
        <button class="dot-btn" style="background:#0E5C53;" title="Verde Kaktu" onclick="setStrokeColor('#0E5C53', false)"></button>
        <button class="dot-btn" style="background:#ED965D;" title="Terracota" onclick="setStrokeColor('#ED965D', false)"></button>
        <button class="dot-btn" style="background:#FFFFFF;" title="Branco (fundo escuro)" onclick="setStrokeColor('#FFFFFF', true)"></button>
        <span style="margin-left:6px;"><strong>Traço:</strong> <span id="swVal">1.5</span>px</span>
        <input type="range" min="0.8" max="2.8" step="0.1" value="1.5" oninput="setStrokeW(this.value)" style="width:100px;">
      </div>
    </div>
  </div>

  <h2>2. Splashscreen da Kaktu (Amostra em dois fundos diferentes)</h2>
  <div class="splash-card">
    <div class="desc" style="margin-top:0;"><code>lottie/interacoes/kaktu_splashscreen.json</code> · <strong>Fundo 100% transparente</strong> · Halo pêssego + Vaso → Cacto brotando → Flor desabrochando · Loop infinito (4,0s, 30 fps)</div>
    <div class="dual-stage">
      <div class="stage-panel stage-kaktu">
        <span class="badge">Fundo 1 — Verde Kaktu (#00CA9D · Splash Original)</span>
        <div class="lottie-box" id="splash1"></div>
      </div>
      <div class="stage-panel stage-light" id="panel2">
        <span class="badge" id="badge2">Fundo 2 — Branco / Claro (#FFFFFF)</span>
        <div class="lottie-box" id="splash2"></div>
      </div>
    </div>
    <div class="bar">
      <button class="pill" onclick="togglePanel2()">🌙 Trocar Fundo 2 (Claro / Escuro)</button>
      <span style="font-size:12.5px;font-weight:700;margin-left:8px;">🌼 Flor modular:</span>
      <span id="pills"></span>
    </div>
  </div>
</div>

<script>
function setStrokeColor(col, darkBg) {{
  document.getElementById("liveOutlineSvg").style.color = col;
  const st = document.getElementById("outlineStage");
  if (darkBg) {{ st.classList.remove("checker"); st.style.background = "#0E5C53"; }}
  else {{ st.classList.add("checker"); st.style.background = ""; }}
}}
function setStrokeW(val) {{
  document.getElementById("swVal").textContent = Number(val).toFixed(1);
  document.getElementById("liveOutlineSvg").setAttribute("stroke-width", val);
}}

const SPLASH = {json.dumps(splash_doc, separators=(",", ":"))};
const SKINS = {json.dumps(skins, separators=(",", ":"))};
let a1 = null, a2 = null, sid = "mandacaru_original", p2Dark = false;

function togglePanel2() {{
  p2Dark = !p2Dark;
  const p = document.getElementById("panel2");
  const b = document.getElementById("badge2");
  p.className = "stage-panel " + (p2Dark ? "stage-dark" : "stage-light");
  b.textContent = p2Dark ? "Fundo 2 — Modo Escuro (#141E1D)" : "Fundo 2 — Branco / Claro (#FFFFFF)";
}}

function loadSplashes() {{
  if (a1) a1.destroy(); if (a2) a2.destroy();
  const sk = SKINS.find(s => s.id === sid) || SKINS[0];
  function makeData() {{
    const d = JSON.parse(JSON.stringify(SPLASH));
    const fl = d.layers.find(l => l.nm === "flor");
    if (fl) fl.shapes = JSON.parse(JSON.stringify(sk.shapes));
    return d;
  }}
  a1 = lottie.loadAnimation({{ container: document.getElementById("splash1"), renderer: "svg", loop: true, autoplay: true, animationData: makeData() }});
  a2 = lottie.loadAnimation({{ container: document.getElementById("splash2"), renderer: "svg", loop: true, autoplay: true, animationData: makeData() }});
}}

function renderPills() {{
  const box = document.getElementById("pills"); box.innerHTML = "";
  SKINS.forEach(s => {{
    const b = document.createElement("button");
    b.className = "pill" + (s.id === sid ? " active" : "");
    b.textContent = s.emoji + " " + s.name;
    b.onclick = () => {{ sid = s.id; renderPills(); loadSplashes(); }};
    box.appendChild(b);
  }});
}}
renderPills(); loadSplashes();
</script></body></html>"""
    with open(PREVIEW_OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  [OK] fabrica/preview_bloco1.html")


if __name__ == "__main__":
    print("=== ATUALIZANDO BLOCO 1 (Icones Limpos + Splashscreen estilo Original) ===")
    s_col = build_icon_colorida()
    s_out = build_icon_contorno()
    splash = build_splashscreen_lottie()
    build_preview(s_col, s_out, splash)
    print("\nPronto! Abra fabrica/preview_bloco1.html ou suba pro GitHub.")
