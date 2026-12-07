import json
import math
import os
import subprocess
import cv2
import numpy as np

OUT_PROJECT = r"C:\Users\Plutox\.gemini\antigravity\scratch\mascote_espinhos"
os.makedirs(OUT_PROJECT, exist_ok=True)
SVG_OUT = os.path.join(OUT_PROJECT, "mascote_kaktu_rig.svg")
LOTTIE_WAVE = os.path.join(OUT_PROJECT, "kaktu_aceno.json")
LOTTIE_LOAD = os.path.join(OUT_PROJECT, "kaktu_loading.json")
PREVIEW_HTML = os.path.join(OUT_PROJECT, "kaktu_preview.html")

VERIFY_DIR = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\rig_verify"
os.makedirs(VERIFY_DIR, exist_ok=True)
REF_PNG = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\rig_ref\pose1_512.png"
LOTTIE_JS = os.path.join(VERIFY_DIR, "lottie.min.js")

# ==============================================================================
# PALETTE
# ==============================================================================
C_TEAL = "#529E96"
C_RIB = "#0E5C53"
C_INK = "#111617"
C_WHITE = "#FFFFFF"
C_YELLOW = "#F7AC16"
C_YELLOW_DOT = "#D6820A"
C_SOIL = "#442E24"
C_POT = "#ED965D"
C_POT_HI = "#F9BE95"
C_POT_SH = "#DD824A"
C_TONGUE = "#E86C5D"
C_SHADOW = "#111617"

def hex_to_rgba01(hx):
    hx = hx.lstrip("#")
    return [round(int(hx[i:i+2], 16) / 255.0, 4) for i in (0, 2, 4)] + [1]

# ==============================================================================
# GEOMETRY PRIMITIVES (Unified Cubic Bezier -> SVG & Lottie!)
# ==============================================================================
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
        v.pop()
        i.pop()
        o.pop()
    return {"v": v, "i": i, "o": o, "c": closed}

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

def thorn_path(bx, by, angle_deg, length=10.0, half_w=2.8):
    rad = math.radians(angle_deg)
    dx, dy = math.cos(rad), math.sin(rad)
    px, py = -dy, dx
    bx -= dx * 2.0
    by -= dy * 2.0
    p0 = (bx - px * half_w, by - py * half_w)
    tip = (bx + dx * (length + 2.0), by + dy * (length + 2.0))
    p1 = (bx + px * half_w, by + py * half_w)
    return poly_path([p0, tip, p1], closed=True)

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

# ==============================================================================
# POLISHED MASCOT GEOMETRY (512x512 artboard)
# ==============================================================================

# 1. LEGS
leg_left_line = path_from_cubics((233, 395), [((233, 412), (235, 426), (235, 442))], closed=False)
foot_left = ellipse_path(223, 446, 19.5, 9.5)

leg_right_line = path_from_cubics((279, 395), [((279, 412), (277, 426), (277, 442))], closed=False)
foot_right = ellipse_path(290, 446, 19.5, 9.5)

# Jumping legs (angled cheerfully outward like Pose 4!)
leg_left_jump = path_from_cubics((233, 395), [((231, 412), (226, 426), (219, 437))], closed=False)
foot_left_jump = ellipse_path(210, 443, 19.0, 9.0, rot_deg=-24)

leg_right_jump = path_from_cubics((279, 395), [((281, 412), (286, 426), (293, 437))], closed=False)
foot_right_jump = ellipse_path(302, 443, 19.0, 9.0, rot_deg=24)

# 2. ARMS (Neutral pose - sleeker vertical mittens!)
arm_left_neutral = path_from_cubics((178, 326), [((162, 336), (154, 356), (154, 378))], closed=False)
hand_left_palm_n = ellipse_path(150, 388, 10.0, 14.0, rot_deg=12)
hand_left_thumb_n = ellipse_path(160, 387, 4.6, 8.0, rot_deg=-22)

arm_right_neutral = path_from_cubics((328, 326), [((344, 336), (352, 356), (352, 378))], closed=False)
hand_right_palm_n = ellipse_path(356, 388, 10.0, 14.0, rot_deg=-12)
hand_right_thumb_n = ellipse_path(346, 387, 4.6, 8.0, rot_deg=22)

# Left arm on hip (like Pose 2!)
arm_left_hip = path_from_cubics((178, 326), [
    ((155, 340), (150, 356), (160, 368)),
    ((168, 376), (180, 376), (190, 374)),
], closed=False)

# Right arm raised waving (like Pose 2 & 3!) - pivot at shoulder (328, 326)
arm_right_wave = path_from_cubics((328, 326), [
    ((352, 326), (376, 306), (384, 274)),
], closed=False)
hand_right_wave_palm = ellipse_path(386, 263, 10.0, 13.5, rot_deg=14)
hand_right_wave_thumb = ellipse_path(376, 265, 4.8, 8.0, rot_deg=-28)

# Both arms raised cheering (for Loading Bounce!)
arm_left_cheer = path_from_cubics((178, 326), [
    ((152, 322), (132, 302), (126, 274)),
], closed=False)
hand_left_cheer_palm = ellipse_path(124, 263, 10.0, 13.5, rot_deg=-14)
hand_left_cheer_thumb = ellipse_path(134, 265, 4.8, 8.0, rot_deg=28)

# 3. POT (vaso)
pot_soil_rim = ellipse_path(254, 248, 93.5, 14.0)
pot_soil = ellipse_path(254, 250, 86.0, 11.0)

pot_body = path_from_cubics((172, 282), [
    ((210, 290), (298, 290), (336, 282)),
    ((328, 324), (320, 362), (313, 388)),
    ((309, 404), (199, 404), (195, 388)),
    ((188, 362), (180, 324), (172, 282)),
], closed=True)

pot_body_hi = path_from_cubics((194, 304), [
    ((199, 302), (205, 305), (206, 311)),
    ((209, 334), (213, 358), (215, 376)),
    ((216, 383), (206, 385), (204, 378)),
    ((201, 360), (196, 336), (192, 312)),
    ((191, 307), (192, 305), (194, 304)),
], closed=True)

pot_body_sh = path_from_cubics((316, 286), [
    ((323, 285), (330, 284), (334, 284)),
    ((326, 324), (318, 362), (311, 387)),
    ((308, 396), (298, 398), (292, 397)),
    ((302, 364), (310, 326), (316, 286)),
], closed=True)

pot_rim = path_from_cubics((162, 248), [
    ((194, 260), (314, 260), (346, 248)),
    ((349, 250), (347, 272), (344, 282)),
    ((343, 286), (339, 288), (332, 289)),
    ((290, 296), (218, 296), (176, 289)),
    ((169, 288), (165, 286), (164, 282)),
    ((161, 272), (159, 250), (162, 248)),
], closed=True)

pot_rim_hi_l = path_from_cubics((174, 260), [
    ((178, 259), (183, 260), (184, 264)),
    ((185, 270), (185, 276), (184, 281)),
    ((183, 285), (176, 285), (175, 281)),
    ((174, 276), (173, 268), (174, 260)),
], closed=True)

pot_rim_hi_r = poly_path([(304, 258), (320, 256), (308, 289), (292, 291)], closed=True)

# 4. FACES
# 4a. Neutral cute open eyes + smile
eye_l = ellipse_path(226, 328, 11.2, 11.2)
eye_l_shine = ellipse_path(229.5, 324.2, 3.2, 3.2)
eye_r = ellipse_path(282, 328, 11.2, 11.2)
eye_r_shine = ellipse_path(285.5, 324.2, 3.2, 3.2)
mouth_smile = path_from_cubics((243, 344), [((246, 357), (262, 357), (265, 344))], closed=False)

# 4b. Happy laughing eyes (^ ^) + open smiling mouth with coral tongue (Pose 2 & 4!)
eye_l_happy = path_from_cubics((214, 330), [((218, 319), (234, 319), (238, 330))], closed=False)
eye_r_happy = path_from_cubics((270, 330), [((274, 319), (290, 319), (294, 330))], closed=False)
mouth_open = path_from_cubics((240, 342), [
    ((248, 341), (260, 341), (268, 342)),
    ((268, 359), (240, 359), (240, 342)),
], closed=True)
mouth_tongue = path_from_cubics((246, 353), [
    ((251, 349), (257, 349), (262, 353)),
    ((258, 358), (250, 358), (246, 353)),
], closed=True)

# 5. CACTUS
cactus_left_arm = path_from_cubics((194, 236), [
    ((150, 234), (120, 204), (118, 162)),
    ((116, 134), (138, 126), (152, 138)),
    ((164, 148), (165, 174), (184, 192)),
    ((188, 208), (192, 224), (194, 236)),
], closed=True)
cactus_left_rib1 = path_from_cubics((135, 135), [((126, 164), (138, 208), (188, 224))], closed=False)
cactus_left_rib2 = path_from_cubics((147, 138), [((142, 164), (156, 196), (188, 210))], closed=False)

cactus_body = path_from_cubics((191, 251), [
    ((176, 194), (168, 138), (182, 98)),
    ((196, 62), (222, 50), (250, 50)),
    ((282, 50), (310, 68), (320, 108)),
    ((328, 148), (324, 202), (315, 251)),
    ((276, 256), (228, 256), (191, 251)),
], closed=True)
body_ribs = [
    path_from_cubics((240, 52), [((202, 72), (190, 146), (204, 251))], closed=False),
    path_from_cubics((246, 51), [((224, 82), (218, 152), (226, 252))], closed=False),
    path_from_cubics((251, 51), [((250, 100), (249, 170), (250, 252))], closed=False),
    path_from_cubics((257, 51), [((276, 84), (280, 154), (275, 252))], closed=False),
    path_from_cubics((264, 52), [((298, 76), (306, 150), (298, 251))], closed=False),
]

cactus_right_arm = path_from_cubics((291, 148), [
    ((284, 174), (288, 194), (308, 197)),
    ((352, 202), (394, 170), (396, 114)),
    ((398, 78), (378, 66), (358, 74)),
    ((340, 82), (336, 104), (324, 122)),
    ((314, 136), (302, 142), (291, 148)),
], closed=True)
cactus_right_rib1 = path_from_cubics((366, 73), [((366, 116), (352, 158), (291, 166))], closed=False)
cactus_right_rib2 = path_from_cubics((380, 77), [((384, 126), (366, 174), (296, 182))], closed=False)

outer_spines = [
    thorn_path(138, 214, 145, 9.0, 2.7),
    thorn_path(120, 184, 168, 9.0, 2.7),
    thorn_path(117, 155, 192, 9.0, 2.7),
    thorn_path(138, 131, -95, 9.0, 2.7),
    thorn_path(174, 114, 195, 9.5, 2.8),
    thorn_path(188, 84, -145, 9.5, 2.8),
    thorn_path(212, 62, -120, 9.5, 2.8),
    thorn_path(248, 50, -90, 9.5, 2.8),
    thorn_path(284, 56, -65, 9.5, 2.8),
    thorn_path(307, 72, -45, 9.5, 2.8),
    thorn_path(368, 71, -85, 9.5, 2.8),
    thorn_path(391, 88, -32, 9.5, 2.8),
    thorn_path(396, 120, 4, 9.5, 2.8),
    thorn_path(384, 156, 30, 9.5, 2.8),
    thorn_path(358, 184, 58, 9.5, 2.8),
    thorn_path(320, 212, 10, 9.0, 2.7),
]

# 6. DAISY FLOWER (continuous outer outline + clean white interior petals!)
DAISY_CX, DAISY_CY = 300.0, 121.0
daisy_petals = []
for k in range(10):
    ang = k * 36.0 - 90.0
    rad = math.radians(ang)
    pcx = DAISY_CX + math.cos(rad) * 26.0
    pcy = DAISY_CY + math.sin(rad) * 26.0
    daisy_petals.append(ellipse_path(pcx, pcy, 16.8, 8.8, rot_deg=ang))
daisy_center = ellipse_path(DAISY_CX, DAISY_CY, 17.2, 17.2)
daisy_dots = [
    ellipse_path(DAISY_CX + math.cos(math.radians(k * (360.0 / 7.0) + 15.0)) * 10.0,
                 DAISY_CY + math.sin(math.radians(k * (360.0 / 7.0) + 15.0)) * 10.0, 1.8, 1.8)
    for k in range(7)
]

# ==============================================================================
# PART 1: WRITE POLISHED LAYERED SVG RIG
# ==============================================================================
svg_lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">',
    '  <title>Mascote Kaktu - Rig Vetorial em Camadas</title>',
    '  <g id="mascote_kaktu">',
    '    <g id="perna_esq">',
    svg_path_el(leg_left_line, stroke=C_INK, sw=6.2),
    svg_path_el(foot_left, fill=C_INK),
    '    </g>',
    '    <g id="perna_dir">',
    svg_path_el(leg_right_line, stroke=C_INK, sw=6.2),
    svg_path_el(foot_right, fill=C_INK),
    '    </g>',
    '    <g id="braco_esq">',
    svg_path_el(arm_left_neutral, stroke=C_INK, sw=6.0),
    svg_path_el(hand_left_palm_n, fill=C_INK),
    svg_path_el(hand_left_thumb_n, fill=C_INK),
    '    </g>',
    '    <g id="braco_dir">',
    svg_path_el(arm_right_neutral, stroke=C_INK, sw=6.0),
    svg_path_el(hand_right_palm_n, fill=C_INK),
    svg_path_el(hand_right_thumb_n, fill=C_INK),
    '    </g>',
    '    <g id="vaso">',
    svg_path_el(pot_soil_rim, fill=C_POT, stroke=C_INK, sw=5.0),
    svg_path_el(pot_soil, fill=C_SOIL),
    svg_path_el(pot_body, fill=C_POT, stroke=C_INK, sw=5.0),
    svg_path_el(pot_body_sh, fill=C_POT_SH),
    svg_path_el(pot_body_hi, fill=C_POT_HI, opacity=0.85),
    svg_path_el(pot_body, fill="none", stroke=C_INK, sw=5.0),
    '    </g>',
    '    <g id="cacto">',
    '      <g id="cacto_espinhos">',
    *[svg_path_el(sp, fill=C_INK) for sp in outer_spines],
    '      </g>',
    '      <g id="cacto_braco_esq">',
    svg_path_el(cactus_left_arm, fill=C_TEAL, stroke=C_INK, sw=5.0),
    svg_path_el(cactus_left_rib1, stroke=C_RIB, sw=3.2),
    svg_path_el(cactus_left_rib2, stroke=C_RIB, sw=3.2),
    svg_path_el(cactus_left_arm, fill="none", stroke=C_INK, sw=5.0),
    '      </g>',
    '      <g id="cacto_corpo">',
    svg_path_el(cactus_body, fill=C_TEAL, stroke=C_INK, sw=5.0),
    *[svg_path_el(rb, stroke=C_RIB, sw=3.2) for rb in body_ribs],
    svg_path_el(cactus_body, fill="none", stroke=C_INK, sw=5.0),
    '      </g>',
    '      <g id="cacto_braco_dir">',
    svg_path_el(cactus_right_arm, fill=C_TEAL, stroke=C_INK, sw=5.0),
    svg_path_el(cactus_right_rib1, stroke=C_RIB, sw=3.2),
    svg_path_el(cactus_right_rib2, stroke=C_RIB, sw=3.2),
    svg_path_el(cactus_right_arm, fill="none", stroke=C_INK, sw=5.0),
    '      </g>',
    '    </g>',
    '    <g id="vaso_borda">',
    svg_path_el(pot_rim, fill=C_POT, stroke=C_INK, sw=5.0),
    svg_path_el(pot_rim_hi_l, fill=C_POT_HI, opacity=0.85),
    svg_path_el(pot_rim_hi_r, fill=C_POT_HI, opacity=0.55),
    svg_path_el(pot_rim, fill="none", stroke=C_INK, sw=5.0),
    '    </g>',
    '    <g id="rosto">',
    '      <g id="olho_esq">',
    svg_path_el(eye_l, fill=C_INK),
    svg_path_el(eye_l_shine, fill=C_WHITE),
    '      </g>',
    '      <g id="olho_dir">',
    svg_path_el(eye_r, fill=C_INK),
    svg_path_el(eye_r_shine, fill=C_WHITE),
    '      </g>',
    '      <g id="boca">',
    svg_path_el(mouth_smile, stroke=C_INK, sw=4.6),
    '      </g>',
    '    </g>',
    '    <g id="flor">',
    # Draw dark sticker outline behind petals, then crisp white fills on top!
    *[svg_path_el(pt, fill="none", stroke=C_INK, sw=6.6) for pt in daisy_petals],
    *[svg_path_el(pt, fill=C_WHITE) for pt in daisy_petals],
    svg_path_el(daisy_center, fill=C_YELLOW),
    *[svg_path_el(dt, fill=C_YELLOW_DOT) for dt in daisy_dots],
    '    </g>',
    '  </g>',
    '</svg>',
]
with open(SVG_OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(svg_lines))
print(f"Wrote polished SVG rig: {SVG_OUT} ({os.path.getsize(SVG_OUT)} bytes)")

# ==============================================================================
# LOTTIE BUILDER HELPERS (100% standard Bodymovin 5.12.2!)
# ==============================================================================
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
        "lc": 2, # round cap
        "lj": 2, # round join
        "ml": 4,
        "bm": 0,
        "nm": nm,
    }

def l_gr(items, nm="Group"):
    # Note: inside a Lottie group, items are painted bottom-to-top in array order?
    # Wait: in Lottie-web, shapes in `shapes` / `it` are rendered from LAST to FIRST!
    # So index 0 is ON TOP, last index before `tr` is AT THE BOTTOM!
    return {"ty": "gr", "it": items + [l_tr()], "nm": nm, "bm": 0}

def shape_fill(bp, color_hex, opacity=100, nm="FillShape"):
    return l_gr([l_sh(bp), l_fl(color_hex, opacity)], nm=nm)

def shape_stroke(bp, color_hex, width, opacity=100, nm="StrokeShape"):
    return l_gr([l_sh(bp), l_st(color_hex, width, opacity)], nm=nm)

def stack_bottom_to_top(bottom_to_top_list):
    """Converts intuitive bottom-to-top paint order into Lottie's top-to-bottom array order!"""
    return list(reversed(bottom_to_top_list))

def kf_1d(keyframes):
    """keyframes: list of (t, val, ease_out_x, ease_out_y, ease_in_x, ease_in_y) or (t, val) for smooth ease."""
    out = []
    for idx, kf in enumerate(keyframes):
        t, val = kf[0], kf[1]
        if idx == len(keyframes) - 1:
            out.append({"t": t, "s": [val]})
        else:
            ox, oy, ix, iy = (kf[2], kf[3], kf[4], kf[5]) if len(kf) >= 6 else (0.42, 0.0, 0.58, 1.0)
            out.append({
                "t": t,
                "s": [val],
                "o": {"x": [ox], "y": [oy]},
                "i": {"x": [ix], "y": [iy]},
            })
    return {"a": 1, "k": out}

def kf_vec(keyframes, is_pos=False):
    """keyframes: list of (t, [x, y]) or (t, [x, y], ox, oy, ix, iy)."""
    out = []
    for idx, kf in enumerate(keyframes):
        t, vec = kf[0], kf[1]
        val3 = [vec[0], vec[1], 0] if is_pos else [vec[0], vec[1], 100]
        if idx == len(keyframes) - 1:
            out.append({"t": t, "s": val3})
        else:
            ox, oy, ix, iy = (kf[2], kf[3], kf[4], kf[5]) if len(kf) >= 6 else (0.42, 0.0, 0.58, 1.0)
            entry = {
                "t": t,
                "s": val3,
                "o": {"x": [ox, ox, ox] if not is_pos else ox, "y": [oy, oy, oy] if not is_pos else oy},
                "i": {"x": [ix, ix, ix] if not is_pos else ix, "y": [iy, iy, iy] if not is_pos else iy},
            }
            if is_pos:
                entry["to"] = [0, 0, 0]
                entry["ti"] = [0, 0, 0]
            out.append(entry)
    return {"a": 1, "k": out}

def make_layer(ind, nm, op, shapes_bottom_to_top, anchor=(256, 256), pos=None, rot=0, scale=(100, 100), opacity=100, parent=None, ip=0):
    if pos is None:
        pos = anchor
    ks = {
        "o": opacity if isinstance(opacity, dict) else {"a": 0, "k": opacity},
        "r": rot if isinstance(rot, dict) else {"a": 0, "k": rot},
        "p": pos if isinstance(pos, dict) else {"a": 0, "k": [pos[0], pos[1], 0]},
        "a": {"a": 0, "k": [anchor[0], anchor[1], 0]},
        "s": scale if isinstance(scale, dict) else {"a": 0, "k": [scale[0], scale[1], 100]},
    }
    layer = {
        "ddd": 0,
        "ind": ind,
        "ty": 4,
        "nm": nm,
        "sr": 1,
        "ks": ks,
        "ao": 0,
        "shapes": stack_bottom_to_top(shapes_bottom_to_top),
        "ip": ip,
        "op": op,
        "st": 0,
        "bm": 0,
    }
    if parent is not None:
        layer["parent"] = parent
    return layer

def make_null(ind, nm, op, anchor=(256, 396), pos=None, rot=0, scale=(100, 100), parent=None):
    if pos is None:
        pos = anchor
    layer = {
        "ddd": 0,
        "ind": ind,
        "ty": 3,
        "nm": nm,
        "sr": 1,
        "ks": {
            "o": {"a": 0, "k": 100},
            "r": rot if isinstance(rot, dict) else {"a": 0, "k": rot},
            "p": pos if isinstance(pos, dict) else {"a": 0, "k": [pos[0], pos[1], 0]},
            "a": {"a": 0, "k": [anchor[0], anchor[1], 0]},
            "s": scale if isinstance(scale, dict) else {"a": 0, "k": [scale[0], scale[1], 100]},
        },
        "ao": 0,
        "ip": 0,
        "op": op,
        "st": 0,
        "bm": 0,
    }
    if parent is not None:
        layer["parent"] = parent
    return layer

# Reusable bottom-to-top shape lists for each body part!
SHAPES_DAISY = (
    [shape_stroke(pt, C_INK, 6.6, nm=f"p_st_{i}") for i, pt in enumerate(daisy_petals)]
    + [shape_fill(pt, C_WHITE, nm=f"p_fl_{i}") for i, pt in enumerate(daisy_petals)]
    + [shape_fill(daisy_center, C_YELLOW, nm="center")]
    + [shape_fill(dt, C_YELLOW_DOT, nm=f"dot_{i}") for i, dt in enumerate(daisy_dots)]
)

SHAPES_CACTUS = (
    [shape_fill(sp, C_INK, nm=f"spine_{i}") for i, sp in enumerate(outer_spines)]
    + [
        shape_fill(cactus_left_arm, C_TEAL, nm="la_fl"),
        shape_stroke(cactus_left_rib1, C_RIB, 3.2, nm="la_r1"),
        shape_stroke(cactus_left_rib2, C_RIB, 3.2, nm="la_r2"),
        shape_stroke(cactus_left_arm, C_INK, 5.0, nm="la_st"),
        shape_fill(cactus_body, C_TEAL, nm="bd_fl"),
    ]
    + [shape_stroke(rb, C_RIB, 3.2, nm=f"bd_r{i}") for i, rb in enumerate(body_ribs)]
    + [
        shape_stroke(cactus_body, C_INK, 5.0, nm="bd_st"),
        shape_fill(cactus_right_arm, C_TEAL, nm="ra_fl"),
        shape_stroke(cactus_right_rib1, C_RIB, 3.2, nm="ra_r1"),
        shape_stroke(cactus_right_rib2, C_RIB, 3.2, nm="ra_r2"),
        shape_stroke(cactus_right_arm, C_INK, 5.0, nm="ra_st"),
    ]
)

SHAPES_POT_BACK = [
    shape_fill(pot_soil_rim, C_POT, nm="soil_rim_fl"),
    shape_stroke(pot_soil_rim, C_INK, 5.0, nm="soil_rim_st"),
    shape_fill(pot_soil, C_SOIL, nm="soil"),
    shape_fill(pot_body, C_POT, nm="pot_fl"),
    shape_fill(pot_body_sh, C_POT_SH, nm="pot_sh"),
    shape_fill(pot_body_hi, C_POT_HI, 85, nm="pot_hi"),
    shape_stroke(pot_body, C_INK, 5.0, nm="pot_st"),
]

SHAPES_POT_RIM = [
    shape_fill(pot_rim, C_POT, nm="rim_fl"),
    shape_fill(pot_rim_hi_l, C_POT_HI, 85, nm="rim_hi_l"),
    shape_fill(pot_rim_hi_r, C_POT_HI, 55, nm="rim_hi_r"),
    shape_stroke(pot_rim, C_INK, 5.0, nm="rim_st"),
]

SHAPES_FACE_HAPPY = [
    shape_stroke(eye_l_happy, C_INK, 4.6, nm="eye_l"),
    shape_stroke(eye_r_happy, C_INK, 4.6, nm="eye_r"),
    shape_fill(mouth_open, C_INK, nm="mouth_bg"),
    shape_fill(mouth_tongue, C_TONGUE, nm="tongue"),
    shape_stroke(mouth_open, C_INK, 2.8, nm="mouth_st"),
]

SHAPES_FACE_NEUTRAL_EYES = [
    shape_fill(eye_l, C_INK, nm="eye_l"),
    shape_fill(eye_l_shine, C_WHITE, nm="eye_l_sh"),
    shape_fill(eye_r, C_INK, nm="eye_r"),
    shape_fill(eye_r_shine, C_WHITE, nm="eye_r_sh"),
]
SHAPES_FACE_NEUTRAL_MOUTH = [
    shape_stroke(mouth_smile, C_INK, 4.6, nm="mouth_smile"),
]

SHAPES_LEGS_STAND = [
    shape_stroke(leg_left_line, C_INK, 6.2, nm="leg_l"),
    shape_fill(foot_left, C_INK, nm="foot_l"),
    shape_stroke(leg_right_line, C_INK, 6.2, nm="leg_r"),
    shape_fill(foot_right, C_INK, nm="foot_r"),
]

SHAPES_GROUND_SHADOW = [
    shape_fill(ellipse_path(256, 456, 78, 12), C_SHADOW, 12, nm="ground_shadow"),
]

# ==============================================================================
# PART 2: LOTTIE ANIMATION 1 — kaktu_aceno.json (Boas-Vindas Acenando, 2.0s loop)
# ==============================================================================
def build_lottie_wave():
    op = 60  # 2.0s @ 30fps
    # Root body controller pivoted at bottom center of pot (254, 396)
    body_rot = kf_1d([
        (0, -2.5),
        (15, 2.8),
        (30, -2.5),
        (45, 2.8),
        (60, -2.5),
    ])
    body_scale = kf_vec([
        (0, [100, 100]),
        (15, [98.5, 101.8]),
        (30, [100, 100]),
        (45, [98.5, 101.8]),
        (60, [100, 100]),
    ])
    # Right waving arm pivoted at shoulder (328, 326): 3 cheerful waves!
    wave_rot = kf_1d([
        (0, -10.0),
        (10, 16.0),
        (20, -14.0),
        (30, 16.0),
        (40, -14.0),
        (50, 14.0),
        (60, -10.0),
    ])
    # Daisy flower subtle follow-through sway around (300, 121)
    daisy_rot = kf_1d([
        (0, -4.0),
        (18, 7.0),
        (34, -5.0),
        (50, 6.0),
        (60, -4.0),
    ])

    # Layer stack (index 0 = FRONT/TOP, last = BACK/BOTTOM!)
    layers = [
        # 1. Daisy flower (front, child of body null ind=10)
        make_layer(1, "flor", op, SHAPES_DAISY, anchor=(DAISY_CX, DAISY_CY), rot=daisy_rot, parent=10),
        # 2. Happy face on pot (child of body null ind=10)
        make_layer(2, "rosto_feliz", op, SHAPES_FACE_HAPPY, anchor=(254, 336), parent=10),
        # 3. Pot rim (child of body null ind=10)
        make_layer(3, "vaso_borda", op, SHAPES_POT_RIM, anchor=(254, 270), parent=10),
        # 4. Cactus body + arms + spines (child of body null ind=10)
        make_layer(4, "cacto", op, SHAPES_CACTUS, anchor=(254, 240), parent=10),
        # 5. Pot body + soil (child of body null ind=10)
        make_layer(5, "vaso", op, SHAPES_POT_BACK, anchor=(254, 340), parent=10),
        # 6. Right waving arm (behind pot edge, child of body null ind=10, pivoted at shoulder!)
        make_layer(6, "braco_dir_aceno", op, [
            shape_stroke(arm_right_wave, C_INK, 6.0, nm="arm_r"),
            shape_fill(hand_right_wave_palm, C_INK, nm="palm_r"),
            shape_fill(hand_right_wave_thumb, C_INK, nm="thumb_r"),
        ], anchor=(328, 326), rot=wave_rot, parent=10),
        # 7. Left arm on hip (child of body null ind=10)
        make_layer(7, "braco_esq_cintura", op, [
            shape_stroke(arm_left_hip, C_INK, 6.0, nm="arm_l"),
        ], anchor=(178, 326), parent=10),
        # 8. Standing legs (planted firmly on ground!)
        make_layer(8, "pernas", op, SHAPES_LEGS_STAND, anchor=(256, 446)),
        # 9. Soft vector ground shadow
        make_layer(9, "sombra_chao", op, SHAPES_GROUND_SHADOW, anchor=(256, 456)),
        # 10. Body controller Null
        make_null(10, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, scale=body_scale),
    ]

    return {
        "v": "5.12.2",
        "fr": 30,
        "ip": 0,
        "op": op,
        "w": 512,
        "h": 512,
        "nm": "Kaktu_Mascote_Aceno",
        "ddd": 0,
        "assets": [],
        "layers": layers,
    }

# ==============================================================================
# PART 3: LOTTIE ANIMATION 2 — kaktu_loading.json (Pulinho Alegre, 1.4s loop)
# ==============================================================================
def build_lottie_loading():
    op = 42  # 1.4s @ 30fps
    # Root bounce controller (pivoted at ground level y=446; shifted +18px down and 92% scale so top spine NEVER clips at apex!)
    jump_pos = kf_vec([
        (0, [254, 464]),
        (6, [254, 468], 0.4, 0.0, 0.6, 1.0),       # anticipation dip
        (16, [254, 434], 0.16, 0.85, 0.35, 1.0),   # apex of hop! (plenty of top margin!)
        (25, [254, 468], 0.65, 0.0, 0.85, 0.6),    # landing impact
        (31, [254, 464], 0.25, 0.8, 0.5, 1.0),     # settle
        (42, [254, 464]),                           # cute pause + blink before next hop
    ], is_pos=True)

    jump_scale = kf_vec([
        (0, [92, 92]),
        (6, [99, 84]),       # squash before jump
        (11, [86, 98]),      # stretch on takeoff
        (16, [90, 95]),      # float at apex
        (22, [88, 97]),      # stretch falling
        (25, [100, 83]),     # squash on landing!
        (31, [90, 94]),      # tiny rebound
        (36, [92, 92]),
        (42, [92, 92]),
    ])

    jump_rot = kf_1d([
        (0, 0.0),
        (6, -2.0),
        (16, 2.5),
        (25, -1.5),
        (31, 0.0),
        (42, 0.0),
    ])

    # Arms rest comfortably downward-outward at rest and sweep joyfully UP during the hop!
    arm_l_rot = kf_1d([
        (0, -76.0),
        (6, -86.0),
        (15, 6.0),     # raised high cheering!
        (25, -82.0),
        (31, -76.0),
        (42, -76.0),
    ])
    arm_r_rot = kf_1d([
        (0, 76.0),
        (6, 86.0),
        (15, -6.0),    # raised high cheering!
        (25, 82.0),
        (31, 76.0),
        (42, 76.0),
    ])

    # Legs kick out gently in midair
    leg_l_rot = kf_1d([(0, 0.0), (6, 0.0), (16, 16.0), (25, 0.0), (42, 0.0)])
    leg_r_rot = kf_1d([(0, 0.0), (6, 0.0), (16, -16.0), (25, 0.0), (42, 0.0)])

    # Daisy flower joyful spin/wiggle on hop!
    daisy_rot = kf_1d([
        (0, 0.0),
        (6, -8.0),
        (17, 18.0),
        (26, -6.0),
        (34, 0.0),
        (42, 0.0),
    ])

    # Ground shadow positioned right under grounded feet (y=473)
    shadow_scale = kf_vec([
        (0, [92, 92]),
        (6, [100, 98]),
        (16, [60, 64]),
        (25, [102, 98]),
        (31, [92, 92]),
        (42, [92, 92]),
    ])
    shadow_op = kf_1d([
        (0, 100),
        (6, 100),
        (16, 45),
        (25, 100),
        (31, 100),
        (42, 100),
    ])

    # Cute eye blink during the standing pause (frames 33-38)!
    blink_scale = kf_vec([
        (0, [100, 100]),
        (33, [100, 100]),
        (35, [105, 12]),  # blink shut!
        (38, [100, 100]), # open again!
        (42, [100, 100]),
    ])

    layers = [
        # 1. Daisy flower
        make_layer(1, "flor", op, SHAPES_DAISY, anchor=(DAISY_CX, DAISY_CY), rot=daisy_rot, parent=12),
        # 2. Neutral cute eyes with blink (visible when grounded: 0..8 and 25..42? Even smoother: show happy face in midair, blinking eyes when resting!)
        make_layer(2, "olhos_piscando", op, SHAPES_FACE_NEUTRAL_EYES, anchor=(254, 328), scale=blink_scale, parent=12,
                   opacity=kf_1d([(0, 100), (7, 100), (8, 0), (24, 0), (25, 100), (42, 100)])),
        make_layer(3, "boca_sorriso", op, SHAPES_FACE_NEUTRAL_MOUTH, anchor=(254, 348), parent=12,
                   opacity=kf_1d([(0, 100), (7, 100), (8, 0), (24, 0), (25, 100), (42, 100)])),
        # 4. Happy laughing face during the jump!
        make_layer(4, "rosto_pulo_feliz", op, SHAPES_FACE_HAPPY, anchor=(254, 336), parent=12,
                   opacity=kf_1d([(0, 0), (7, 0), (8, 100), (24, 100), (25, 0), (42, 0)])),
        # 5. Pot rim
        make_layer(5, "vaso_borda", op, SHAPES_POT_RIM, anchor=(254, 270), parent=12),
        # 6. Cactus
        make_layer(6, "cacto", op, SHAPES_CACTUS, anchor=(254, 240), parent=12),
        # 7. Pot body + soil
        make_layer(7, "vaso", op, SHAPES_POT_BACK, anchor=(254, 340), parent=12),
        # 8. Right arm (cheer shape rotated cleanly from shoulder!)
        make_layer(8, "braco_dir", op, [
            shape_stroke(arm_right_wave, C_INK, 6.0, nm="arm_r"),
            shape_fill(hand_right_wave_palm, C_INK, nm="palm_r"),
            shape_fill(hand_right_wave_thumb, C_INK, nm="thumb_r"),
        ], anchor=(328, 326), rot=arm_r_rot, parent=12),
        # 9. Left arm
        make_layer(9, "braco_esq", op, [
            shape_stroke(arm_left_cheer, C_INK, 6.0, nm="arm_l"),
            shape_fill(hand_left_cheer_palm, C_INK, nm="palm_l"),
            shape_fill(hand_left_cheer_thumb, C_INK, nm="thumb_l"),
        ], anchor=(178, 326), rot=arm_l_rot, parent=12),
        # 10. Left leg (pivoted at hip 233, 396)
        make_layer(10, "perna_esq", op, [
            shape_stroke(leg_left_line, C_INK, 6.2, nm="leg_l"),
            shape_fill(foot_left, C_INK, nm="foot_l"),
        ], anchor=(233, 396), rot=leg_l_rot, parent=12),
        # 11. Right leg (pivoted at hip 279, 396)
        make_layer(11, "perna_dir", op, [
            shape_stroke(leg_right_line, C_INK, 6.2, nm="leg_r"),
            shape_fill(foot_right, C_INK, nm="foot_r"),
        ], anchor=(279, 396), rot=leg_r_rot, parent=12),
        # 12. Jump root controller Null
        make_null(12, "pulo_ctrl", op, anchor=(254, 446), pos=jump_pos, rot=jump_rot, scale=jump_scale),
        # 13. Dynamic ground shadow (stays on floor right beneath grounded feet!)
        make_layer(13, "sombra_chao", op, SHAPES_GROUND_SHADOW, anchor=(256, 456), pos=(256, 474), scale=shadow_scale, opacity=shadow_op),
    ]

    return {
        "v": "5.12.2",
        "fr": 30,
        "ip": 0,
        "op": op,
        "w": 512,
        "h": 512,
        "nm": "Kaktu_Mascote_Loading",
        "ddd": 0,
        "assets": [],
        "layers": layers,
    }

wave_data = build_lottie_wave()
load_data = build_lottie_loading()

with open(LOTTIE_WAVE, "w", encoding="utf-8") as f:
    json.dump(wave_data, f, separators=(",", ":"))
with open(LOTTIE_LOAD, "w", encoding="utf-8") as f:
    json.dump(load_data, f, separators=(",", ":"))

print(f"Wrote {LOTTIE_WAVE} ({os.path.getsize(LOTTIE_WAVE):,} bytes)")
print(f"Wrote {LOTTIE_LOAD} ({os.path.getsize(LOTTIE_LOAD):,} bytes)")

# ==============================================================================
# PART 4: WRITE INTERACTIVE STANDALONE HTML PREVIEW (works offline too!)
# ==============================================================================
with open(LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js_code = f.read()

preview_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Mascote Kaktu — Prévia das Animações Lottie</title>
<style>
  :root {{ --bg: #F6F8F7; --card: #FFFFFF; --text: #142220; --sub: #546966; --border: #DCE5E3; }}
  body.dark {{ --bg: #121A19; --card: #1C2726; --text: #F0F5F4; --sub: #9BB0AD; --border: #2C3B39; }}
  body {{ margin:0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background:var(--bg); color:var(--text); padding:32px 20px; transition: background .25s, color .25s; }}
  .wrap {{ max-width: 920px; margin: 0 auto; }}
  header {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:16px; margin-bottom:28px; }}
  h1 {{ margin:0; font-size:24px; }}
  p.lead {{ margin:4px 0 0; color:var(--sub); font-size:14px; }}
  .controls {{ display:flex; gap:10px; }}
  button {{ border:1px solid var(--border); background:var(--card); color:var(--text); padding:9px 14px; border-radius:10px; font-weight:600; cursor:pointer; font-size:13px; }}
  button:hover {{ border-color:#529E96; }}
  .grid {{ display:grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap:22px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:20px; padding:22px; display:flex; flex-direction:column; align-items:center; box-shadow: 0 8px 24px rgba(0,0,0,.04); }}
  .stage {{ width:300px; height:300px; display:flex; align-items:center; justify-content:center; }}
  .title {{ font-weight:700; font-size:17px; margin-top:8px; }}
  .meta {{ color:var(--sub); font-size:13px; margin-top:4px; text-align:center; }}
  .pill {{ display:inline-block; background:#E6F4F2; color:#0E5C53; padding:3px 10px; border-radius:99px; font-size:12px; font-weight:700; margin-top:8px; }}
  body.dark .pill {{ background:#1F3A37; color:#7DD3C9; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>🌵 Mascote Kaktu — Animações Lottie Vetoriais</h1>
      <p class="lead">Arquivos 100% vetoriais (sem imagens embutidas), prontos para Android, iOS, Flutter, React Native e Web.</p>
    </div>
    <div class="controls">
      <button onclick="document.body.classList.toggle('dark')">🌓 Modo Claro / Escuro</button>
      <button id="playBtn" onclick="togglePlay()">⏸ Pausar</button>
    </div>
  </header>
  <div class="grid">
    <div class="card">
      <div id="anim-wave" class="stage"></div>
      <div class="title">1. Boas-Vindas Acenando</div>
      <div class="meta">kaktu_aceno.json · 512×512 · 30 fps · Loop 2,0s</div>
      <div class="pill">{os.path.getsize(LOTTIE_WAVE)/1024:.1f} KB</div>
    </div>
    <div class="card">
      <div id="anim-load" class="stage"></div>
      <div class="title">2. Pulinho de Loading</div>
      <div class="meta">kaktu_loading.json · 512×512 · 30 fps · Loop 1,4s</div>
      <div class="pill">{os.path.getsize(LOTTIE_LOAD)/1024:.1f} KB</div>
    </div>
  </div>
</div>
<script>{lottie_js_code}</script>
<script>
const waveData = {json.dumps(wave_data, separators=(",", ":"))};
const loadData = {json.dumps(load_data, separators=(",", ":"))};
const a1 = lottie.loadAnimation({{ container: document.getElementById('anim-wave'), renderer: 'svg', loop: true, autoplay: true, animationData: waveData }});
const a2 = lottie.loadAnimation({{ container: document.getElementById('anim-load'), renderer: 'svg', loop: true, autoplay: true, animationData: loadData }});
let playing = true;
function togglePlay() {{
  playing = !playing;
  if (playing) {{ a1.play(); a2.play(); document.getElementById('playBtn').textContent = '⏸ Pausar'; }}
  else {{ a1.pause(); a2.pause(); document.getElementById('playBtn').textContent = '▶ Reproduzir'; }}
}}
</script>
</body>
</html>"""
with open(PREVIEW_HTML, "w", encoding="utf-8") as f:
    f.write(preview_html)
print(f"Wrote interactive preview: {PREVIEW_HTML}")

# ==============================================================================
# PART 5: RENDER REAL LOTTIE-WEB KEYFRAMES VIA HEADLESS EDGE FOR VISUAL QA!
# ==============================================================================
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# 5a. Polished SVG comparison
svg_html = os.path.join(VERIFY_DIR, "svg_preview2.html")
with open(svg_html, "w", encoding="utf-8") as f:
    f.write(f'<!DOCTYPE html><html><body style="margin:0;background:#fff;width:512px;height:512px;overflow:hidden;"><img src="file:///{SVG_OUT.replace(os.sep, "/")}" width="512" height="512" style="display:block;"/></body></html>')
svg_png = os.path.join(VERIFY_DIR, "svg_render_v2.png")
subprocess.run([edge, "--headless=new", "--disable-gpu", f"--screenshot={svg_png}", "--window-size=512,512", "--hide-scrollbars", f"file:///{svg_html.replace(os.sep, '/')}"], check=True, capture_output=True)
ref_img = cv2.imread(REF_PNG)
svg_img = cv2.resize(cv2.imread(svg_png), (512, 512))
cv2.imwrite(os.path.join(VERIFY_DIR, "compare_ref_vs_svg_v2.png"), np.hstack([ref_img, svg_img]))

# 5b. Render a 5-frame contact sheet of EACH Lottie animation rendered by REAL lottie-web!
def render_lottie_strip(data, frame_list, out_png):
    n = len(frame_list)
    tile = 280
    w_tot = tile * n
    divs = "\n".join([f'<div style="width:{tile}px;height:{tile}px;position:relative;border-right:1px solid #eee;box-sizing:border-box;"><div id="c{i}" style="width:{tile}px;height:{tile}px;"></div><div style="position:absolute;bottom:4px;left:8px;font:12px sans-serif;color:#888;">f={fr}</div></div>' for i, fr in enumerate(frame_list)])
    calls = "\n".join([f"var a{i}=lottie.loadAnimation({{container:document.getElementById('c{i}'),renderer:'svg',loop:false,autoplay:false,animationData:D}});a{i}.goToAndStop({fr},true);" for i, fr in enumerate(frame_list)])
    html = f"""<!DOCTYPE html><html><body style="margin:0;background:#fff;display:flex;width:{w_tot}px;height:{tile}px;overflow:hidden;">
{divs}
<script>{lottie_js_code}</script>
<script>const D={json.dumps(data, separators=(",", ":"))};{calls}</script>
</body></html>"""
    hp = out_png + ".html"
    with open(hp, "w", encoding="utf-8") as f:
        f.write(html)
    subprocess.run([edge, "--headless=new", "--disable-gpu", f"--screenshot={out_png}", f"--window-size={w_tot},{tile}", "--hide-scrollbars", f"file:///{hp.replace(os.sep, '/')}"], check=True, capture_output=True)

render_lottie_strip(wave_data, [0, 10, 20, 30, 45], os.path.join(VERIFY_DIR, "lottie_wave_strip.png"))
render_lottie_strip(load_data, [0, 6, 16, 25, 35], os.path.join(VERIFY_DIR, "lottie_load_strip.png"))
print("Rendered real lottie-web verification strips!")
