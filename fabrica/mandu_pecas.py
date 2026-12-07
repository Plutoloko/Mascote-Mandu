"""
Fabrica do Mandu — Biblioteca Modular de Pecas Vetoriais Limpas (100% stdlib Python).
Usa exatamente as curvas vetoriais oficiais e a paleta Kaktu do mascote Mandu.
"""
import json
import math
import os

# ==============================================================================
# PALETA OFICIAL KAKTU (MANDU)
# ==============================================================================
C_TEAL = "#529E96"
C_RIB = "#0E5C53"
C_INK = "#111617"
C_WHITE = "#FFFFFF"
C_GOLD = "#FDAD0C"
C_SOIL = "#442E24"
C_POT = "#ED965D"
C_POT_HI = "#F9BE95"
C_POT_SH = "#DD824A"
C_CORAL = "#E86C5D"
C_WATER = "#4FC3F7"
C_WATER_HI = "#B3E5FC"
C_LILAC = "#C59AF2"
C_PINK = "#FF8DA1"

DAISY_ANCHOR = (300.0, 121.0)

# ==============================================================================
# PRIMITIVAS VETORIAIS & LOTTIE v5.12.2
# ==============================================================================
def hex_to_rgba01(hx):
    hx = hx.lstrip("#")
    return [round(int(hx[i:i+2], 16) / 255.0, 4) for i in (0, 2, 4)] + [1]

def path_from_cubics(start, segments, closed=False):
    v = [[round(float(start[0]), 2), round(float(start[1]), 2)]]
    o = []
    i = [[0.0, 0.0]]
    for (c1, c2, e) in segments:
        px, py = v[-1]
        o.append([round(c1[0] - px, 2), round(c1[1] - py, 2)])
        v.append([round(float(e[0]), 2), round(float(e[1]), 2)])
        i.append([round(c2[0] - e[0], 2), round(c2[1] - e[1], 2)])
    o.append([0.0, 0.0])
    if closed and math.hypot(v[-1][0] - v[0][0], v[-1][1] - v[0][1]) < 1e-2:
        i[0] = i[-1]
        v.pop(); i.pop(); o.pop()
    return {"v": v, "i": i, "o": o, "c": closed}

def ellipse_path(cx, cy, rx, ry, rot_deg=0.0):
    k = 0.5522847498307936
    rad = math.radians(rot_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    def tf(x, y): return [round(cx + x * ca - y * sa, 2), round(cy + x * sa + y * ca, 2)]
    def dv(x, y): return [round(x * ca - y * sa, 2), round(x * sa + y * ca, 2)]
    v = [tf(0, -ry), tf(rx, 0), tf(0, ry), tf(-rx, 0)]
    o = [dv(rx * k, 0), dv(0, ry * k), dv(-rx * k, 0), dv(0, -ry * k)]
    i = [dv(-rx * k, 0), dv(0, -ry * k), dv(rx * k, 0), dv(0, ry * k)]
    return {"v": v, "i": i, "o": o, "c": True}

def poly_path(pts, closed=True):
    v = [[round(float(x), 2), round(float(y), 2)] for x, y in pts]
    z = [[0.0, 0.0] for _ in v]
    return {"v": v, "i": z, "o": z, "c": closed}

def thorn_path(bx, by, angle_deg, length=9.5, half_w=2.8):
    rad = math.radians(angle_deg)
    dx, dy = math.cos(rad), math.sin(rad)
    px, py = -dy, dx
    bx -= dx * 2.0; by -= dy * 2.0
    p0 = (bx - px * half_w, by - py * half_w)
    tip = (bx + dx * (length + 2.0), by + dy * (length + 2.0))
    p1 = (bx + px * half_w, by + py * half_w)
    return poly_path([p0, tip, p1], closed=True)

def star4_path(cx, cy, r_out=11.0, r_in=3.6):
    pts = []
    for k in range(8):
        ang = math.radians(k * 45.0 - 90.0)
        r = r_out if k % 2 == 0 else r_in
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    return poly_path(pts, closed=True)

def star5_path(cx, cy, r_out=12.0, r_in=5.2):
    pts = []
    for k in range(10):
        ang = math.radians(k * 36.0 - 90.0)
        r = r_out if k % 2 == 0 else r_in
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    return poly_path(pts, closed=True)

def heart_path(cx, cy, s=1.0):
    return path_from_cubics((cx, cy + 8.5 * s), [
        ((cx - 11.5 * s, cy + 1.0 * s), (cx - 12.5 * s, cy - 8.5 * s), (cx - 5.5 * s, cy - 9.0 * s)),
        ((cx - 1.5 * s, cy - 9.2 * s), (cx - 0.3 * s, cy - 5.2 * s), (cx, cy - 3.6 * s)),
        ((cx + 0.3 * s, cy - 5.2 * s), (cx + 1.5 * s, cy - 9.2 * s), (cx + 5.5 * s, cy - 9.0 * s)),
        ((cx + 12.5 * s, cy - 8.5 * s), (cx + 11.5 * s, cy + 1.0 * s), (cx, cy + 8.5 * s)),
    ], closed=True)

def l_tr():
    return {
        "ty": "tr", "p": {"a": 0, "k": [0, 0]}, "a": {"a": 0, "k": [0, 0]},
        "s": {"a": 0, "k": [100, 100]}, "r": {"a": 0, "k": 0},
        "o": {"a": 0, "k": 100}, "sk": {"a": 0, "k": 0}, "sa": {"a": 0, "k": 0},
        "nm": "Transform",
    }

def l_sh(bp, nm="Path"):
    return {"ty": "sh", "d": 1, "ks": {"a": 0, "k": bp}, "nm": nm}

def l_fl(color_hex, opacity=100, nm="Fill"):
    return {"ty": "fl", "c": {"a": 0, "k": hex_to_rgba01(color_hex)}, "o": {"a": 0, "k": opacity}, "r": 1, "bm": 0, "nm": nm}

def l_st(color_hex, width, opacity=100, nm="Stroke"):
    return {
        "ty": "st", "c": {"a": 0, "k": hex_to_rgba01(color_hex)},
        "o": {"a": 0, "k": opacity}, "w": {"a": 0, "k": width},
        "lc": 2, "lj": 2, "ml": 4, "bm": 0, "nm": nm,
    }

def l_gr(items, nm="Group"):
    return {"ty": "gr", "it": items + [l_tr()], "nm": nm, "bm": 0}

def shape_fill(bp, color_hex, opacity=100, nm="F"):
    return l_gr([l_sh(bp), l_fl(color_hex, opacity)], nm=nm)

def shape_stroke(bp, color_hex, width, opacity=100, nm="S"):
    return l_gr([l_sh(bp), l_st(color_hex, width, opacity)], nm=nm)

def stack_b2t(items):
    return list(reversed(items))

def kf_1d(keyframes):
    out = []
    for idx, kf in enumerate(keyframes):
        t, val = kf[0], kf[1]
        if idx == len(keyframes) - 1:
            out.append({"t": t, "s": [val]})
        else:
            ox, oy, ix, iy = (kf[2], kf[3], kf[4], kf[5]) if len(kf) >= 6 else (0.42, 0.0, 0.58, 1.0)
            out.append({"t": t, "s": [val], "o": {"x": [ox], "y": [oy]}, "i": {"x": [ix], "y": [iy]}})
    return {"a": 1, "k": out}

def kf_vec(keyframes, is_pos=False):
    out = []
    for idx, kf in enumerate(keyframes):
        t, vec = kf[0], kf[1]
        val3 = [vec[0], vec[1], 0] if is_pos else [vec[0], vec[1], 100]
        if idx == len(keyframes) - 1:
            out.append({"t": t, "s": val3})
        else:
            ox, oy, ix, iy = (kf[2], kf[3], kf[4], kf[5]) if len(kf) >= 6 else (0.42, 0.0, 0.58, 1.0)
            entry = {
                "t": t, "s": val3,
                "o": {"x": [ox, ox, ox] if not is_pos else ox, "y": [oy, oy, oy] if not is_pos else oy},
                "i": {"x": [ix, ix, ix] if not is_pos else ix, "y": [iy, iy, iy] if not is_pos else iy},
            }
            if is_pos:
                entry["to"] = [0, 0, 0]; entry["ti"] = [0, 0, 0]
            out.append(entry)
    return {"a": 1, "k": out}

def make_layer(ind, nm, op, shapes_b2t, anchor=(256, 256), pos=None, rot=0, scale=(100, 100), opacity=100, parent=None, ip=0, already_lottie_order=False):
    if pos is None:
        pos = anchor
    ks = {
        "o": opacity if isinstance(opacity, dict) else {"a": 0, "k": opacity},
        "r": rot if isinstance(rot, dict) else {"a": 0, "k": rot},
        "p": pos if isinstance(pos, dict) else {"a": 0, "k": [pos[0], pos[1], 0]},
        "a": {"a": 0, "k": [anchor[0], anchor[1], 0]},
        "s": scale if isinstance(scale, dict) else {"a": 0, "k": [scale[0], scale[1], 100]},
    }
    lyr = {
        "ddd": 0, "ind": ind, "ty": 4, "nm": nm, "sr": 1,
        "ks": ks, "ao": 0,
        "shapes": shapes_b2t if already_lottie_order else stack_b2t(shapes_b2t),
        "ip": ip, "op": op, "st": 0, "bm": 0,
    }
    if parent is not None:
        lyr["parent"] = parent
    return lyr

def make_null(ind, nm, op, anchor=(256, 456), pos=None, rot=0, scale=(100, 100), parent=None):
    if pos is None:
        pos = anchor
    lyr = {
        "ddd": 0, "ind": ind, "ty": 3, "nm": nm, "sr": 1,
        "ks": {
            "o": {"a": 0, "k": 0},
            "r": rot if isinstance(rot, dict) else {"a": 0, "k": rot},
            "p": pos if isinstance(pos, dict) else {"a": 0, "k": [pos[0], pos[1], 0]},
            "a": {"a": 0, "k": [anchor[0], anchor[1], 0]},
            "s": scale if isinstance(scale, dict) else {"a": 0, "k": [scale[0], scale[1], 100]},
        },
        "ao": 0, "ip": 0, "op": op, "st": 0, "bm": 0,
    }
    if parent is not None:
        lyr["parent"] = parent
    return lyr

def build_lottie_doc(nm, op, layers, fr=30, w=512, h=512):
    return {"v": "5.12.2", "fr": fr, "ip": 0, "op": op, "w": w, "h": h, "nm": nm, "ddd": 0, "assets": [], "layers": layers}

# ==============================================================================
# PECAS BASE DO MANDU (GEOMETRIA OFICIAL LIMPA)
# ==============================================================================
def shapes_shadow():
    return [shape_fill(ellipse_path(256, 464, 86, 13), C_INK, opacity=12, nm="sombra")]

def shapes_legs(style="neutro"):
    if style == "pulando":
        ll = path_from_cubics((233, 395), [((231, 412), (226, 426), (219, 437))], False)
        fl = ellipse_path(210, 443, 19.0, 9.0, -24)
        lr = path_from_cubics((279, 395), [((281, 412), (286, 426), (293, 437))], False)
        fr = ellipse_path(302, 443, 19.0, 9.0, 24)
    elif style == "lotus":
        ll = path_from_cubics((232, 395), [((218, 412), (212, 426), (238, 428))], False)
        fl = ellipse_path(243, 428, 12.0, 7.0, 12)
        lr = path_from_cubics((280, 395), [((294, 412), (300, 426), (274, 428))], False)
        fr = ellipse_path(269, 428, 12.0, 7.0, -12)
    else:
        ll = path_from_cubics((233, 395), [((233, 412), (235, 426), (235, 442))], False)
        fl = ellipse_path(223, 446, 19.5, 9.5)
        lr = path_from_cubics((279, 395), [((279, 412), (277, 426), (277, 442))], False)
        fr = ellipse_path(290, 446, 19.5, 9.5)
    return (
        [shape_stroke(ll, C_INK, 6.2, nm="ll"), shape_fill(fl, C_INK, nm="fl")],
        [shape_stroke(lr, C_INK, 6.2, nm="lr"), shape_fill(fr, C_INK, nm="fr")],
    )

def shapes_pot_body():
    pot_soil_rim = ellipse_path(254, 248, 93.5, 14.0)
    pot_soil = ellipse_path(254, 250, 86.0, 11.0)
    pot_body = path_from_cubics((172, 282), [
        ((210, 290), (298, 290), (336, 282)),
        ((328, 324), (320, 362), (313, 388)),
        ((309, 404), (199, 404), (195, 388)),
        ((188, 362), (180, 324), (172, 282)),
    ], True)
    pot_body_hi = path_from_cubics((194, 304), [
        ((199, 302), (205, 305), (206, 311)),
        ((209, 334), (213, 358), (215, 376)),
        ((216, 383), (206, 385), (204, 378)),
        ((201, 360), (196, 336), (192, 312)),
        ((191, 307), (192, 305), (194, 304)),
    ], True)
    pot_body_sh = path_from_cubics((316, 286), [
        ((323, 285), (330, 284), (334, 284)),
        ((326, 324), (318, 362), (311, 387)),
        ((308, 396), (298, 398), (292, 397)),
        ((302, 364), (310, 326), (316, 286)),
    ], True)
    return [
        shape_fill(pot_soil_rim, C_POT, nm="pr"),
        shape_stroke(pot_soil_rim, C_INK, 5.0, nm="prs"),
        shape_fill(pot_soil, C_SOIL, nm="ps"),
        shape_fill(pot_body, C_POT, nm="pb"),
        shape_fill(pot_body_sh, C_POT_SH, nm="pbsh"),
        shape_fill(pot_body_hi, C_POT_HI, 85, nm="pbhi"),
        shape_stroke(pot_body, C_INK, 5.0, nm="pbs"),
    ]

def shapes_pot_rim():
    pot_rim = path_from_cubics((162, 248), [
        ((194, 260), (314, 260), (346, 248)),
        ((349, 250), (347, 272), (344, 282)),
        ((343, 286), (339, 288), (332, 289)),
        ((290, 296), (218, 296), (176, 289)),
        ((169, 288), (165, 286), (164, 282)),
        ((161, 272), (159, 250), (162, 248)),
    ], True)
    pot_rim_hi_l = path_from_cubics((174, 260), [
        ((178, 259), (183, 260), (184, 264)),
        ((185, 270), (185, 276), (184, 281)),
        ((183, 285), (176, 285), (175, 281)),
        ((174, 276), (173, 268), (174, 260)),
    ], True)
    pot_rim_hi_r = poly_path([(304, 258), (320, 256), (308, 289), (292, 291)], True)
    return [
        shape_fill(pot_rim, C_POT, nm="rm"),
        shape_fill(pot_rim_hi_l, C_POT_HI, 85, nm="rmhl"),
        shape_fill(pot_rim_hi_r, C_POT_HI, 55, nm="rmhr"),
        shape_stroke(pot_rim, C_INK, 5.0, nm="rms"),
    ]

def shapes_cactus():
    c_left = path_from_cubics((194, 236), [
        ((150, 234), (120, 204), (118, 162)),
        ((116, 134), (138, 126), (152, 138)),
        ((164, 148), (165, 174), (184, 192)),
        ((188, 208), (192, 224), (194, 236)),
    ], True)
    cl_r1 = path_from_cubics((135, 135), [((126, 164), (138, 208), (188, 224))], False)
    cl_r2 = path_from_cubics((147, 138), [((142, 164), (156, 196), (188, 210))], False)

    c_body = path_from_cubics((191, 251), [
        ((176, 194), (168, 138), (182, 98)),
        ((196, 62), (222, 50), (250, 50)),
        ((282, 50), (310, 68), (320, 108)),
        ((328, 148), (324, 202), (315, 251)),
        ((276, 256), (228, 256), (191, 251)),
    ], True)
    ribs = [
        path_from_cubics((240, 52), [((202, 72), (190, 146), (204, 251))], False),
        path_from_cubics((246, 51), [((224, 82), (218, 152), (226, 252))], False),
        path_from_cubics((251, 51), [((250, 100), (249, 170), (250, 252))], False),
        path_from_cubics((257, 51), [((276, 84), (280, 154), (275, 252))], False),
        path_from_cubics((264, 52), [((298, 76), (306, 150), (298, 251))], False),
    ]

    c_right = path_from_cubics((291, 148), [
        ((284, 174), (288, 194), (308, 197)),
        ((352, 202), (394, 170), (396, 114)),
        ((398, 78), (378, 66), (358, 74)),
        ((340, 82), (336, 104), (324, 122)),
        ((314, 136), (302, 142), (291, 148)),
    ], True)
    cr_r1 = path_from_cubics((366, 73), [((366, 116), (352, 158), (291, 166))], False)
    cr_r2 = path_from_cubics((380, 77), [((384, 126), (366, 174), (296, 182))], False)

    spines = [
        thorn_path(138, 214, 145, 9.0, 2.7), thorn_path(120, 184, 168, 9.0, 2.7),
        thorn_path(117, 155, 192, 9.0, 2.7), thorn_path(138, 131, -95, 9.0, 2.7),
        thorn_path(174, 114, 195, 9.5, 2.8), thorn_path(188, 84, -145, 9.5, 2.8),
        thorn_path(212, 62, -120, 9.5, 2.8), thorn_path(248, 50, -90, 9.5, 2.8),
        thorn_path(284, 56, -65, 9.5, 2.8),  thorn_path(307, 72, -45, 9.5, 2.8),
        thorn_path(368, 71, -85, 9.5, 2.8),  thorn_path(391, 88, -32, 9.5, 2.8),
        thorn_path(396, 120, 4, 9.5, 2.8),   thorn_path(384, 156, 30, 9.5, 2.8),
        thorn_path(358, 184, 58, 9.5, 2.8),  thorn_path(320, 212, 10, 9.0, 2.7),
    ]

    out = [shape_fill(sp, C_INK, nm=f"sp{i}") for i, sp in enumerate(spines)]
    out += [
        shape_fill(c_left, C_TEAL, nm="cl"), shape_stroke(cl_r1, C_RIB, 3.2, nm="cl1"),
        shape_stroke(cl_r2, C_RIB, 3.2, nm="cl2"), shape_stroke(c_left, C_INK, 5.0, nm="cls"),
        shape_fill(c_body, C_TEAL, nm="cb"),
        *[shape_stroke(r, C_RIB, 3.2, nm=f"rb{i}") for i, r in enumerate(ribs)],
        shape_stroke(c_body, C_INK, 5.0, nm="cbs"),
        shape_fill(c_right, C_TEAL, nm="cr"), shape_stroke(cr_r1, C_RIB, 3.2, nm="cr1"),
        shape_stroke(cr_r2, C_RIB, 3.2, nm="cr2"), shape_stroke(c_right, C_INK, 5.0, nm="crs"),
    ]
    return out

# ==============================================================================
# CATALOGO DE OLHOS (9 OPCOES PRONTAS)
# ==============================================================================
def shapes_eyes(style="normal"):
    if style == "feliz":
        el = path_from_cubics((214, 330), [((218, 319), (234, 319), (238, 330))], False)
        er = path_from_cubics((270, 330), [((274, 319), (290, 319), (294, 330))], False)
        return [shape_stroke(el, C_INK, 4.8, nm="el"), shape_stroke(er, C_INK, 4.8, nm="er")]
    if style == "piscadela":
        el = ellipse_path(226, 328, 11.2, 11.2)
        els = ellipse_path(229.5, 324.2, 3.2, 3.2)
        er = path_from_cubics((270, 330), [((274, 319), (290, 319), (294, 330))], False)
        return [shape_fill(el, C_INK, nm="el"), shape_fill(els, C_WHITE, nm="els"), shape_stroke(er, C_INK, 4.8, nm="er")]
    if style == "fechado":
        el = path_from_cubics((214, 327), [((218, 336), (234, 336), (238, 327))], False)
        er = path_from_cubics((270, 327), [((274, 336), (290, 336), (294, 327))], False)
        return [shape_stroke(el, C_INK, 4.5, nm="el"), shape_stroke(er, C_INK, 4.5, nm="er")]
    if style == "oculos":
        lens_l = path_from_cubics((206, 318), [((220, 316), (238, 317), (246, 320)), ((246, 334), (236, 342), (224, 342)), ((210, 342), (205, 332), (206, 318))], True)
        lens_r = path_from_cubics((262, 320), [((270, 317), (288, 316), (302, 318)), ((303, 332), (298, 342), (284, 342)), ((272, 342), (262, 334), (262, 320))], True)
        bridge = poly_path([(244, 322), (264, 322)], False)
        gl_l = poly_path([(214, 321), (221, 321), (215, 336), (209, 336)], True)
        gl_r = poly_path([(270, 321), (277, 321), (271, 336), (265, 336)], True)
        return [
            shape_stroke(bridge, C_INK, 4.5, nm="br"),
            shape_fill(lens_l, C_INK, nm="ll"), shape_fill(lens_r, C_INK, nm="lr"),
            shape_fill(gl_l, C_WHITE, 45, nm="gl"), shape_fill(gl_r, C_WHITE, 45, nm="gr"),
        ]
    if style == "coracao":
        hl = heart_path(226, 328, 1.15)
        hr = heart_path(282, 328, 1.15)
        return [
            shape_fill(hl, C_CORAL, nm="hl"), shape_stroke(hl, C_INK, 2.2, nm="hls"),
            shape_fill(hr, C_CORAL, nm="hr"), shape_stroke(hr, C_INK, 2.2, nm="hrs"),
        ]
    if style == "estrela":
        sl = star5_path(226, 328, 13.0, 5.8)
        sr = star5_path(282, 328, 13.0, 5.8)
        return [
            shape_fill(sl, C_GOLD, nm="sl"), shape_stroke(sl, C_INK, 2.6, nm="sls"),
            shape_fill(sr, C_GOLD, nm="sr"), shape_stroke(sr, C_INK, 2.6, nm="srs"),
        ]
    if style == "surpreso":
        el = ellipse_path(226, 327, 13.0, 13.0)
        els = ellipse_path(230, 322.5, 4.0, 4.0)
        er = ellipse_path(282, 327, 13.0, 13.0)
        ers = ellipse_path(286, 322.5, 4.0, 4.0)
        return [
            shape_fill(el, C_INK, nm="el"), shape_fill(els, C_WHITE, nm="els"),
            shape_fill(er, C_INK, nm="er"), shape_fill(ers, C_WHITE, nm="ers"),
        ]
    if style == "triste":
        el = ellipse_path(226, 330, 10.2, 10.2)
        els = ellipse_path(229, 326.5, 3.0, 3.0)
        er = ellipse_path(282, 330, 10.2, 10.2)
        ers = ellipse_path(285, 326.5, 3.0, 3.0)
        bl = poly_path([(214, 316), (232, 311)], False)
        br = poly_path([(294, 316), (276, 311)], False)
        return [
            shape_fill(el, C_INK, nm="el"), shape_fill(els, C_WHITE, nm="els"),
            shape_fill(er, C_INK, nm="er"), shape_fill(ers, C_WHITE, nm="ers"),
            shape_stroke(bl, C_INK, 3.6, nm="bl"), shape_stroke(br, C_INK, 3.6, nm="br"),
        ]
    # default: "normal"
    el = ellipse_path(226, 328, 11.2, 11.2)
    els = ellipse_path(229.5, 324.2, 3.2, 3.2)
    er = ellipse_path(282, 328, 11.2, 11.2)
    ers = ellipse_path(285.5, 324.2, 3.2, 3.2)
    return [
        shape_fill(el, C_INK, nm="el"), shape_fill(els, C_WHITE, nm="els"),
        shape_fill(er, C_INK, nm="er"), shape_fill(ers, C_WHITE, nm="ers"),
    ]

# ==============================================================================
# CATALOGO DE BOCAS (7 OPCOES PRONTAS)
# ==============================================================================
def shapes_mouth(style="sorriso"):
    if style == "risada":
        mo = path_from_cubics((240, 342), [((248, 341), (260, 341), (268, 342)), ((268, 359), (240, 359), (240, 342))], True)
        mt = path_from_cubics((246, 353), [((251, 349), (257, 349), (262, 353)), ((258, 358), (250, 358), (246, 353))], True)
        return [shape_fill(mo, C_INK, nm="mo"), shape_fill(mt, C_CORAL, nm="mt")]
    if style == "neutra":
        m = poly_path([(245, 349), (263, 349)], False)
        return [shape_stroke(m, C_INK, 4.4, nm="m")]
    if style == "surpresa":
        m = ellipse_path(254, 351, 7.5, 9.0)
        return [shape_fill(m, C_INK, nm="m")]
    if style == "triste":
        m = path_from_cubics((244, 355), [((249, 345), (259, 345), (264, 355))], False)
        return [shape_stroke(m, C_INK, 4.5, nm="m")]
    if style == "ofegante":
        mo = ellipse_path(254, 350, 9.5, 7.5)
        tg = ellipse_path(254, 358, 6.2, 7.5)
        return [shape_fill(mo, C_INK, nm="mo"), shape_fill(tg, C_CORAL, nm="tg"), shape_stroke(tg, C_INK, 2.4, nm="tgs")]
    if style == "serena":
        m = path_from_cubics((247, 347), [((251, 353), (257, 353), (261, 347))], False)
        return [shape_stroke(m, C_INK, 4.0, nm="m")]
    # default: "sorriso"
    m = path_from_cubics((243, 344), [((246, 357), (262, 357), (265, 344))], False)
    return [shape_stroke(m, C_INK, 4.6, nm="m")]

# ==============================================================================
# CATALOGO DE BRACOS (6 POSES PRONTAS) -> (left_shapes, right_shapes)
# ==============================================================================
def shapes_arms(style="neutro"):
    # Helpers individuais
    l_neut = [
        shape_stroke(path_from_cubics((178, 326), [((162, 336), (154, 356), (154, 378))], False), C_INK, 6.0, nm="al"),
        shape_fill(ellipse_path(150, 388, 10.0, 14.0, 12), C_INK, nm="hlp"),
        shape_fill(ellipse_path(160, 387, 4.6, 8.0, -22), C_INK, nm="hlt"),
    ]
    r_neut = [
        shape_stroke(path_from_cubics((328, 326), [((344, 336), (352, 356), (352, 378))], False), C_INK, 6.0, nm="ar"),
        shape_fill(ellipse_path(356, 388, 10.0, 14.0, -12), C_INK, nm="hrp"),
        shape_fill(ellipse_path(346, 387, 4.6, 8.0, 22), C_INK, nm="hrt"),
    ]
    l_hip = [
        shape_stroke(path_from_cubics((178, 326), [((155, 340), (150, 356), (160, 368)), ((168, 376), (180, 376), (190, 374))], False), C_INK, 6.0, nm="al"),
    ]
    r_hip = [
        shape_stroke(path_from_cubics((328, 326), [((351, 340), (356, 356), (346, 368)), ((338, 376), (326, 376), (316, 374))], False), C_INK, 6.0, nm="ar"),
    ]
    l_cheer = [
        shape_stroke(path_from_cubics((178, 326), [((152, 322), (132, 302), (126, 274))], False), C_INK, 6.0, nm="al"),
        shape_fill(ellipse_path(124, 263, 10.0, 13.5, -14), C_INK, nm="hlp"),
        shape_fill(ellipse_path(134, 265, 4.8, 8.0, 28), C_INK, nm="hlt"),
    ]
    r_wave = [
        shape_stroke(path_from_cubics((328, 326), [((352, 326), (376, 306), (384, 274))], False), C_INK, 6.0, nm="ar"),
        shape_fill(ellipse_path(386, 263, 10.0, 13.5, 14), C_INK, nm="hrp"),
        shape_fill(ellipse_path(376, 265, 4.8, 8.0, -28), C_INK, nm="hrt"),
    ]
    l_zen = [
        shape_stroke(path_from_cubics((178, 326), [((158, 348), (166, 374), (192, 386))], False), C_INK, 6.0, nm="al"),
        shape_fill(ellipse_path(198, 386, 9.0, 6.5, 10), C_INK, nm="hlp"),
    ]
    r_zen = [
        shape_stroke(path_from_cubics((328, 326), [((348, 348), (340, 374), (314, 386))], False), C_INK, 6.0, nm="ar"),
        shape_fill(ellipse_path(308, 386, 9.0, 6.5, -10), C_INK, nm="hrp"),
    ]
    r_kpop = [
        shape_stroke(path_from_cubics((328, 326), [((356, 322), (372, 304), (374, 280))], False), C_INK, 6.0, nm="ar"),
        shape_fill(ellipse_path(374, 272, 9.5, 11.0, 8), C_INK, nm="hrp"),
        shape_fill(ellipse_path(370, 260, 4.0, 9.0, -25), C_INK, nm="fi1"),
        shape_fill(ellipse_path(378, 260, 4.0, 9.0, 25), C_INK, nm="fi2"),
    ]

    if style == "aceno":       return l_hip, r_wave
    if style == "cintura":     return l_hip, r_hip
    if style == "comemorando": return l_cheer, r_wave
    if style == "meditando":   return l_zen, r_zen
    if style == "coracao_kpop":return l_hip, r_kpop
    return l_neut, r_neut

# ==============================================================================
# CARREGADOR DE FLORES MODULARES (rig/skins/flores_catalogo.json)
# ==============================================================================
def load_flower_catalog(repo_root):
    p = os.path.join(repo_root, "rig", "skins", "flores_catalogo.json")
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    return {s["id"]: s["shapes"] for s in data["skins"]}

# ==============================================================================
# ACESSORIOS MINIMALISTAS ANIMADOS (7 OPCOES) -> retorna lista de Lottie layers
# ==============================================================================
def build_accessory_layers(acc_name, op, next_ind):
    layers = []
    if acc_name == "brilhos":
        spots = [(108, 108, 12.0, 0), (416, 152, 10.0, op // 3), (402, 232, 8.5, (2 * op) // 3)]
        for k, (x, y, sz, shift) in enumerate(spots):
            t1 = (shift + op // 2) % op
            sc = kf_vec([(0, [45, 45]), (op // 4, [115, 115]), (op // 2, [45, 45]), ((3 * op) // 4, [115, 115]), (op, [45, 45])])
            rot = kf_1d([(0, 0), (op, 90)])
            sh = [shape_fill(star4_path(x, y, sz, sz * 0.34), C_GOLD, nm=f"st{k}")]
            layers.append(make_layer(next_ind + k, f"brilho_{k}", op, sh, anchor=(x, y), scale=sc, rot=rot))
    elif acc_name == "coracoes":
        spots = [(392, 224, 1.05, 0), (118, 178, 0.85, 1), (414, 150, 0.72, 2)]
        for k, (x, y, s, idx) in enumerate(spots):
            dy = 26 if idx != 1 else 20
            pos = kf_vec([(0, [x, y + 8]), (op // 2, [x + (6 if k % 2 == 0 else -6), y - dy]), (op, [x, y + 8])], is_pos=True)
            sc = kf_vec([(0, [82, 82]), (op // 2, [112, 112]), (op, [82, 82])])
            sh = [shape_fill(heart_path(x, y, s), C_CORAL, nm="h"), shape_stroke(heart_path(x, y, s), C_INK, 2.2, nm="hs")]
            layers.append(make_layer(next_ind + k, f"coracao_{k}", op, sh, anchor=(x, y), pos=pos, scale=sc))
    elif acc_name == "sol":
        sx, sy = 96.0, 96.0
        rays = []
        for k in range(8):
            a = math.radians(k * 45.0)
            p1 = (sx + math.cos(a) * 28, sy + math.sin(a) * 28)
            p2 = (sx + math.cos(a) * 38, sy + math.sin(a) * 38)
            rays.append(shape_stroke(poly_path([p1, p2], False), C_GOLD, 4.5, nm=f"r{k}"))
        sh = rays + [shape_fill(ellipse_path(sx, sy, 21, 21), C_GOLD, nm="sd"), shape_stroke(ellipse_path(sx, sy, 21, 21), C_INK, 3.6, nm="sds")]
        rot = kf_1d([(0, 0), (op, 45)])
        layers.append(make_layer(next_ind, "sol", op, sh, anchor=(sx, sy), rot=rot))
    elif acc_name == "gota_agua":
        bx, by = 412.0, 212.0
        bubble = ellipse_path(bx, by, 30, 26)
        drop = path_from_cubics((bx, by - 13), [((bx + 9, by - 2), (bx + 12, by + 6), (bx, by + 13)), ((bx - 12, by + 6), (bx - 9, by - 2), (bx, by - 13))], True)
        sh = [
            shape_fill(bubble, C_WHITE, nm="bb"), shape_stroke(bubble, C_INK, 4.0, nm="bbs"),
            shape_fill(drop, C_WATER, nm="dr"), shape_stroke(drop, C_INK, 2.6, nm="drs"),
        ]
        pos = kf_vec([(0, [bx, by]), (op // 2, [bx, by - 10]), (op, [bx, by])], is_pos=True)
        layers.append(make_layer(next_ind, "balao_agua", op, sh, anchor=(bx, by), pos=pos))
    elif acc_name == "zzz":
        zs = [(368, 178, 12.0, 0), (394, 140, 15.5, 1), (422, 102, 19.0, 2)]
        for k, (x, y, sz, idx) in enumerate(zs):
            hw = sz * 0.45; hh = sz * 0.52
            zpath = poly_path([(x - hw, y - hh), (x + hw, y - hh), (x - hw, y + hh), (x + hw, y + hh)], False)
            sh = [shape_stroke(zpath, C_RIB, 4.2, nm=f"z{k}")]
            pos = kf_vec([(0, [x, y + 6]), (op // 2, [x + 4, y - 10]), (op, [x, y + 6])], is_pos=True)
            opa = kf_1d([(0, 40 if idx == 2 else 85), (op // 2, 100 if idx != 0 else 65), (op, 40 if idx == 2 else 85)])
            layers.append(make_layer(next_ind + k, f"zzz_{k}", op, sh, anchor=(x, y), pos=pos, opacity=opa))
    elif acc_name == "confete":
        pieces = [
            (92, 86, C_GOLD, 18), (154, 62, C_CORAL, -24), (370, 58, C_PINK, 32),
            (428, 104, C_TEAL, -18), (82, 194, C_LILAC, 26), (434, 206, C_GOLD, -30),
        ]
        for k, (x, y, col, r0) in enumerate(pieces):
            rect = poly_path([(x - 7, y - 4), (x + 7, y - 4), (x + 7, y + 4), (x - 7, y + 4)], True)
            sh = [shape_fill(rect, col, nm=f"cf{k}"), shape_stroke(rect, C_INK, 1.8, nm=f"cfs{k}")]
            pos = kf_vec([(0, [x, y - 12]), (op // 2, [x + (10 if k % 2 == 0 else -10), y + 18]), (op, [x, y - 12])], is_pos=True)
            rot = kf_1d([(0, r0), (op // 2, r0 + 180), (op, r0 + 360)])
            layers.append(make_layer(next_ind + k, f"confete_{k}", op, sh, anchor=(x, y), pos=pos, rot=rot))
    return layers
