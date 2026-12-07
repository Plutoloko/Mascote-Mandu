import json
import math
import os
import subprocess
import cv2
import numpy as np

VERIFY_DIR = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\rig_verify"
os.makedirs(VERIFY_DIR, exist_ok=True)

DAISY_CX, DAISY_CY = 300.0, 121.0
C_INK = "#111617"
C_STAR_GOLD = "#FDAD0C"

# ==============================================================================
# SELF-CONTAINED GEOMETRY & LOTTIE PRIMITIVES (Zero side effects on import!)
# ==============================================================================
def hex_to_rgba01(hx):
    hx = hx.lstrip("#")
    return [round(int(hx[i:i+2], 16) / 255.0, 4) for i in (0, 2, 4)] + [1]

def ellipse_path(cx, cy, rx, ry, rot_deg=0.0):
    k = 0.5522847498307936
    rad = math.radians(rot_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    def tf(x, y):
        return [round(cx + x * ca - y * sa, 2), round(cy + x * sa + y * ca, 2)]
    def dv(x, y):
        return [round(x * ca - y * sa, 2), round(x * sa + y * ca, 2)]
    v = [tf(0, -ry), tf(rx, 0), tf(0, ry), tf(-rx, 0)]
    o = [dv(rx * k, 0), dv(0, ry * k), dv(-rx * k, 0), dv(0, -ry * k)]
    i = [dv(-rx * k, 0), dv(0, -ry * k), dv(rx * k, 0), dv(0, ry * k)]
    return {"v": v, "i": i, "o": o, "c": True}

def poly_path(pts, closed=True):
    v = [[round(float(x), 2), round(float(y), 2)] for x, y in pts]
    z = [[0.0, 0.0] for _ in v]
    return {"v": v, "i": z, "o": z, "c": closed}

def bezier_to_svg_d(bp):
    v, i, o, c = bp["v"], bp["i"], bp["o"], bp["c"]
    n = len(v)
    parts = [f"M {v[0][0]:.2f} {v[0][1]:.2f}"]
    count = n if c else n - 1
    for k in range(count):
        nk = (k + 1) % n
        p0, p1 = v[k], v[nk]
        c1 = (p0[0] + o[k][0], p0[1] + o[k][1])
        c2 = (p1[0] + i[nk][0], p1[1] + i[nk][1])
        if (abs(o[k][0]) < 1e-4 and abs(o[k][1]) < 1e-4 and
            abs(i[nk][0]) < 1e-4 and abs(i[nk][1]) < 1e-4):
            parts.append(f"L {p1[0]:.2f} {p1[1]:.2f}")
        else:
            parts.append(f"C {c1[0]:.2f} {c1[1]:.2f}, {c2[0]:.2f} {c2[1]:.2f}, {p1[0]:.2f} {p1[1]:.2f}")
    if c:
        parts.append("Z")
    return " ".join(parts)

def svg_path_el(bp, fill="none", stroke="none", sw=0, opacity=1.0):
    d = bezier_to_svg_d(bp)
    attrs = [f'd="{d}"', f'fill="{fill}"']
    if stroke != "none" and sw > 0:
        attrs.append(f'stroke="{stroke}"')
        attrs.append(f'stroke-width="{sw:.2f}"')
        attrs.append('stroke-linecap="round"')
        attrs.append('stroke-linejoin="round"')
    if opacity < 0.999:
        attrs.append(f'opacity="{opacity:.2f}"')
    return f'    <path {" ".join(attrs)} />'

def l_tr():
    return {
        "ty": "tr",
        "p": {"a": 0, "k": [0, 0]},
        "a": {"a": 0, "k": [0, 0]},
        "s": {"a": 0, "k": [100, 100]},
        "r": {"a": 0, "k": 0},
        "o": {"a": 0, "k": 100},
        "sk": {"a": 0, "k": 0},
        "sa": {"a": 0, "k": 0},
        "nm": "Transform",
    }

def l_sh(bp, nm="Path"):
    return {"ty": "sh", "d": 1, "ks": {"a": 0, "k": bp}, "nm": nm}

def l_fl(color_hex, opacity=100, nm="Fill"):
    return {
        "ty": "fl",
        "c": {"a": 0, "k": hex_to_rgba01(color_hex)},
        "o": {"a": 0, "k": opacity},
        "r": 1,
        "bm": 0,
        "nm": nm,
    }

def l_st(color_hex, width, opacity=100, nm="Stroke"):
    return {
        "ty": "st",
        "c": {"a": 0, "k": hex_to_rgba01(color_hex)},
        "o": {"a": 0, "k": opacity},
        "w": {"a": 0, "k": width},
        "lc": 2,
        "lj": 2,
        "ml": 4,
        "bm": 0,
        "nm": nm,
    }

def l_gr(items, nm="Group"):
    return {"ty": "gr", "it": items + [l_tr()], "nm": nm, "bm": 0}

def shape_fill(bp, color_hex, opacity=100, nm="FillShape"):
    return l_gr([l_sh(bp), l_fl(color_hex, opacity)], nm=nm)

def shape_stroke(bp, color_hex, width, opacity=100, nm="StrokeShape"):
    return l_gr([l_sh(bp), l_st(color_hex, width, opacity)], nm=nm)

def stack_bottom_to_top(bottom_to_top_list):
    """Converts intuitive bottom-to-top paint order into Lottie's top-to-bottom array order."""
    return list(reversed(bottom_to_top_list))

# ==============================================================================
# EXACT MANDACARU & MODULAR FLOWER GEOMETRY (Anchored at (300, 121))
# ==============================================================================
def starburst_path(cx, cy, n_points=10, r_outer=25.2, r_inner=16.8, start_deg=-96.0):
    """Crisp N-pointed golden starburst center matching the original Mandu reference."""
    pts = []
    step = 360.0 / (n_points * 2)
    for k in range(n_points * 2):
        ang = math.radians(start_deg + k * step)
        r = r_outer if (k % 2 == 0) else r_inner
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    return poly_path(pts, closed=True)

def compute_valley_r(n_petals, r_mid, rx, ry):
    """Computes the exact outer intersection radius between adjacent petals so notches connect cleanly."""
    half = math.radians(180.0 / n_petals)
    ch, sh = math.cos(half), math.sin(half)
    # Solve ((r*ch - r_mid)/rx)^2 + (r*sh/ry)^2 = 1 for largest root r
    A = (ch / rx) ** 2 + (sh / ry) ** 2
    B = -2.0 * r_mid * ch / (rx ** 2)
    C = (r_mid / rx) ** 2 - 1.0
    disc = max(0.0, B * B - 4.0 * A * C)
    return (-B + math.sqrt(disc)) / (2.0 * A)

def build_flower_geometry(
    petal_color="#FFFFFF",
    center_color=C_STAR_GOLD,
    center_glow=None,
    n_petals=10,
    start_deg=-96.0,
    r_mid=25.8,
    rx=18.2,
    ry=8.9,
    r_star_out=25.2,
    r_star_in=16.6,
    outer_sw=6.0,
    notch_len=5.8,
    notch_sw=1.55,
    center_circle_r=None,
):
    """
    Returns (svg_els, lottie_shapes_lottie_order) centered at (300, 121).
    Clean unified petal silhouette (zero overlapping internal loops!) + delicate radial petal notches
    + crisp golden starburst center — matching orig_flower_crop.png faithfully!
    """
    petals = []
    for k in range(n_petals):
        ang = start_deg + k * (360.0 / n_petals)
        rad = math.radians(ang)
        pcx = DAISY_CX + math.cos(rad) * r_mid
        pcy = DAISY_CY + math.sin(rad) * r_mid
        petals.append(ellipse_path(pcx, pcy, rx, ry, rot_deg=ang))

    lottie_b2t = []
    svg_els = []

    # 1. Crisp outer dark silhouette stroke behind all petals (clean sticker border)
    for idx, p in enumerate(petals):
        lottie_b2t.append(shape_stroke(p, C_INK, outer_sw, nm=f"p_out_{idx}"))
        svg_els.append(svg_path_el(p, fill="none", stroke=C_INK, sw=outer_sw))

    # 2. Clean solid fills for all petals + solid core fill (100% spotless interior, zero loops!)
    for idx, p in enumerate(petals):
        lottie_b2t.append(shape_fill(p, petal_color, nm=f"p_fl_{idx}"))
        svg_els.append(svg_path_el(p, fill=petal_color))

    core_fill = ellipse_path(DAISY_CX, DAISY_CY, r_mid * 0.72, r_mid * 0.72)
    lottie_b2t.append(shape_fill(core_fill, petal_color, nm="p_core"))
    svg_els.append(svg_path_el(core_fill, fill=petal_color))

    # 3. Clean short radial petal dividing notches seamlessly connected to each valley
    if notch_sw > 0 and notch_len > 0:
        valley_r = compute_valley_r(n_petals, r_mid, rx, ry)
        r_out = valley_r + 0.8
        r_in = max(18.0, valley_r - notch_len)
        for k in range(n_petals):
            valley_ang = math.radians(start_deg + (k + 0.5) * (360.0 / n_petals))
            p_out = (DAISY_CX + math.cos(valley_ang) * r_out, DAISY_CY + math.sin(valley_ang) * r_out)
            p_in = (DAISY_CX + math.cos(valley_ang) * r_in, DAISY_CY + math.sin(valley_ang) * r_in)
            notch = poly_path([p_out, p_in], closed=False)
            lottie_b2t.append(shape_stroke(notch, C_INK, notch_sw, nm=f"p_nt_{k}"))
            svg_els.append(svg_path_el(notch, fill="none", stroke=C_INK, sw=notch_sw))

    # 4. Centerpiece: crisp 10-pointed starburst (original Mandacaru) or rounded disc (Girassol)
    if center_circle_r is not None:
        if center_glow:
            halo = starburst_path(DAISY_CX, DAISY_CY, n_points=n_petals, r_outer=center_circle_r + 3.8, r_inner=center_circle_r + 0.6, start_deg=start_deg)
            lottie_b2t.append(shape_fill(halo, center_glow, 65, nm="c_glow"))
            svg_els.append(svg_path_el(halo, fill=center_glow, opacity=0.65))
        c_disc = ellipse_path(DAISY_CX, DAISY_CY, center_circle_r, center_circle_r)
        lottie_b2t.append(shape_fill(c_disc, center_color, nm="c_disc"))
        lottie_b2t.append(shape_stroke(c_disc, C_INK, 2.2, nm="c_disc_st"))
        svg_els.append(svg_path_el(c_disc, fill=center_color, stroke=C_INK, sw=2.2))
    else:
        if center_glow:
            star_halo = starburst_path(DAISY_CX, DAISY_CY, n_points=n_petals, r_outer=r_star_out + 1.8, r_inner=r_star_in + 0.8, start_deg=start_deg)
            lottie_b2t.append(shape_fill(star_halo, center_glow, 38, nm="star_glow"))
            svg_els.append(svg_path_el(star_halo, fill=center_glow, opacity=0.38))
        star_main = starburst_path(DAISY_CX, DAISY_CY, n_points=n_petals, r_outer=r_star_out, r_inner=r_star_in, start_deg=start_deg)
        lottie_b2t.append(shape_fill(star_main, center_color, nm="star_center"))
        svg_els.append(svg_path_el(star_main, fill=center_color))

    return svg_els, stack_bottom_to_top(lottie_b2t)

# ==============================================================================
# MODULAR FLOWER SKINS CATALOG (All plug cleanly into the "flor" slot at (300, 121)!)
# ==============================================================================
FLOWER_SKINS = [
    {
        "id": "mandacaru_original",
        "name": "Mandacaru (Original)",
        "emoji": "🌼",
        "desc": "Flor branca de 10 pétalas arredondadas com miolo estrelado dourado — fiel ao mascote original.",
        "swatch": "#FFFFFF",
        "accent": "#FDAD0C",
        "geom": lambda: build_flower_geometry(
            petal_color="#FFFFFF", center_color="#FDAD0C", center_glow="#FFE594",
            n_petals=10, start_deg=-96.0, r_mid=25.8, rx=18.2, ry=8.9,
            r_star_out=25.2, r_star_in=16.6, outer_sw=6.0, notch_len=5.6, notch_sw=1.5
        ),
    },
    {
        "id": "hibisco_rosa",
        "name": "Hibisco Rosa",
        "emoji": "🌺",
        "desc": "Pétalas largas rosa-chiclete com miolo dourado tropical.",
        "swatch": "#FF8DA1",
        "accent": "#FDAD0C",
        "geom": lambda: build_flower_geometry(
            petal_color="#FF8DA1", center_color="#FDAD0C", center_glow="#FFD466",
            n_petals=6, start_deg=-90.0, r_mid=24.5, rx=19.5, ry=13.5,
            r_star_out=22.2, r_star_in=13.5, outer_sw=6.0, notch_len=6.0, notch_sw=1.6
        ),
    },
    {
        "id": "girassol",
        "name": "Girassol",
        "emoji": "🌻",
        "desc": "12 pétalas amarelo-sol vibrantes com miolo chocolate quentinho.",
        "swatch": "#FFC425",
        "accent": "#5A3724",
        "geom": lambda: build_flower_geometry(
            petal_color="#FFC425", center_color="#5A3724", center_glow="#E08B1A",
            n_petals=12, start_deg=-90.0, r_mid=26.2, rx=17.5, ry=7.8,
            outer_sw=5.8, notch_len=5.2, notch_sw=1.45, center_circle_r=15.5
        ),
    },
    {
        "id": "orquidea_roxa",
        "name": "Orquídea Lilás",
        "emoji": "🌸",
        "desc": "Pétalas lilás suaves com centro dourado delicado.",
        "swatch": "#C59AF2",
        "accent": "#FDAD0C",
        "geom": lambda: build_flower_geometry(
            petal_color="#C59AF2", center_color="#FDAD0C", center_glow="#FFE699",
            n_petals=8, start_deg=-90.0, r_mid=25.2, rx=18.5, ry=10.8,
            r_star_out=23.2, r_star_in=14.8, outer_sw=6.0, notch_len=5.6, notch_sw=1.55
        ),
    },
    {
        "id": "flor_coral",
        "name": "Flor Sertão",
        "emoji": "🧡",
        "desc": "Tom coral-terracota combinando com o vasinho do Mandu.",
        "swatch": "#FFAC6E",
        "accent": "#FFF3C4",
        "geom": lambda: build_flower_geometry(
            petal_color="#FFAC6E", center_color="#FFF3C4", center_glow="#FFFFFF",
            n_petals=10, start_deg=-96.0, r_mid=25.8, rx=18.0, ry=8.8,
            r_star_out=24.6, r_star_in=15.8, outer_sw=6.0, notch_len=5.6, notch_sw=1.5
        ),
    },
    {
        "id": "sem_flor",
        "name": "Sem Flor",
        "emoji": "🌵",
        "desc": "Visual minimalista sem florzinha — ideal para estágios de muda ou broto.",
        "swatch": "#529E96",
        "accent": "#0E5C53",
        "geom": lambda: ([], []),
    },
]

def get_default_mandacaru_flower():
    return FLOWER_SKINS[0]["geom"]()

if __name__ == "__main__":
    svg_els, _ = get_default_mandacaru_flower()
    test_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="240 61 120 120" width="280" height="280">
      <rect x="240" y="61" width="120" height="120" fill="#529E96"/>
      {"".join(svg_els)}
    </svg>"""
    tp = os.path.join(VERIFY_DIR, "new_flower_test.html")
    with open(tp, "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html><html><body style="margin:0;overflow:hidden;width:280px;height:280px;">{test_svg}</body></html>')
    out_png = os.path.join(VERIFY_DIR, "new_flower_render.png")
    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    subprocess.run([edge, "--headless=new", "--disable-gpu", f"--screenshot={out_png}", "--window-size=280,280", "--hide-scrollbars", f"file:///{tp.replace(os.sep, '/')}"], check=True, capture_output=True)
    orig = cv2.resize(cv2.imread(os.path.join(VERIFY_DIR, "orig_flower_crop.png")), (280, 280))
    newf = cv2.resize(cv2.imread(out_png), (280, 280))
    cv2.imwrite(os.path.join(VERIFY_DIR, "compare_flower_orig_vs_new.png"), np.hstack([orig, newf]))

    skin_svgs = []
    for sk in FLOWER_SKINS[:5]:
        sels, _ = sk["geom"]()
        skin_svgs.append(f'<div style="display:flex;flex-direction:column;align-items:center;font-family:sans-serif;font-size:13px;font-weight:700;color:#111617;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="242 63 116 116" width="150" height="150" style="background:#529E96;border-radius:18px;">{"".join(sels)}</svg><div style="margin-top:6px;">{sk["name"]}</div></div>')
    sp = os.path.join(VERIFY_DIR, "all_skins_test.html")
    with open(sp, "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html><html><body style="margin:0;padding:18px;background:#F7FAF9;display:flex;gap:14px;width:850px;height:220px;box-sizing:border-box;">{"".join(skin_svgs)}</body></html>')
    skins_png = os.path.join(VERIFY_DIR, "all_flower_skins_qa.png")
    subprocess.run([edge, "--headless=new", "--disable-gpu", f"--screenshot={skins_png}", "--window-size=850,220", "--hide-scrollbars", f"file:///{sp.replace(os.sep, '/')}"], check=True, capture_output=True)
    print("Saved spotless compare_flower_orig_vs_new.png and all_flower_skins_qa.png!")
