import json
import math
import os
import sys

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig

OUT_PROJECT = rig.OUT_PROJECT
VERIFY_DIR = rig.VERIFY_DIR
LOTTIE_SHADE = os.path.join(OUT_PROJECT, "kaktu_sombra.json")

# Cozy dim-light palette matching Kaktu brand!
C_LAMP_SHADE = "#D9965B"
C_LAMP_SHADE_DARK = "#B8733B"
C_LAMP_STAND = "#4B5658"
C_BULB = "#FFE28A"
C_DIM_LIGHT = "#FFE8A3"
C_BOOK_COVER = "#0E5C53"
C_BOOK_PAGE = "#FFF8EC"
C_BOOK_LINE = "#C8BEB0"
C_CHEEK = "#F2846E"

# Mascot positioned slightly right-center at 86% scale so the compact minimalist lamp sits cleanly on the left!
MASCOT_SCALE = 86.0
MASCOT_GROUND_X = 286.0
MASCOT_GROUND_Y = 466.0

# ==============================================================================
# 1. COMPACT, MINIMALIST READING LAMP ON LEFT (slim & lightweight — matches window scale!)
# ==============================================================================
# Small slim floor reading lamp at x=62..138, height from floor y=462 up to curved neck y=236!
# Base pad on ground (68, 462)
lamp_base = rig.ellipse_path(72, 460, 22.0, 6.5)
# Thin graceful arched stem rising cleanly from base (72, 456) up to lamp shade mount (106, 232)
lamp_stem = rig.path_from_cubics((72, 456), [
    ((70, 360), (68, 260), (80, 230)),
    ((88, 214), (104, 216), (112, 230)),
], closed=False)

# Cute compact domed lampshade tilted ~28 deg toward Mandu's book (centered around (118, 240), ~48x34px!)
lamp_shade = rig.path_from_cubics((94, 242), [
    ((102, 222), (124, 216), (138, 228)),
    ((146, 236), (148, 248), (144, 256)),
    ((128, 254), (108, 250), (94, 242)),
], closed=True)

# Warm glowing little bulb peeking slightly beneath the shade rim
lamp_bulb = rig.ellipse_path(122, 253, 8.5, 6.5, rot_deg=18)

# Soft dim cone of warm lamp light falling gently toward Mandu's reading corner!
lamp_cone = rig.poly_path([
    (102, 250), (142, 256), (274, 444), (92, 444),
], closed=True)
lamp_halo = rig.ellipse_path(124, 256, 26.0, 22.0, rot_deg=18)

# ==============================================================================
# 2. CUTE LITTLE OPEN BOOK HELD IN MANDU'S HANDS (in mascot local 512x512 coords!)
# ==============================================================================
# Positioned neatly at bottom-center of pot (x=254, y=366..406) so the face above (y=320..356) is 100% clear!
# Open book cover (slightly V-shaped bottom spine at (254, 405))
book_cover_l = rig.path_from_cubics((254, 404), [
    ((238, 402), (222, 398), (208, 396)),
    ((208, 384), (210, 372), (212, 362)),
    ((226, 364), (242, 368), (254, 372)),
    ((254, 384), (254, 394), (254, 404)),
], closed=True)
book_cover_r = rig.path_from_cubics((254, 404), [
    ((270, 402), (286, 398), (300, 396)),
    ((300, 384), (298, 372), (296, 362)),
    ((282, 364), (266, 368), (254, 372)),
    ((254, 384), (254, 394), (254, 404)),
], closed=True)

# Cream top page edges peeking cleanly above cover
book_pages_l = rig.path_from_cubics((254, 370), [
    ((242, 364), (226, 360), (214, 358)),
    ((213, 361), (213, 364), (213, 366)),
    ((226, 368), (242, 371), (254, 375)),
], closed=True)
book_pages_r = rig.path_from_cubics((254, 370), [
    ((266, 364), (282, 360), (294, 358)),
    ((295, 361), (295, 364), (295, 366)),
    ((282, 368), (266, 371), (254, 375)),
], closed=True)

# Tiny cute leaf emblem on book cover (subtle Kaktu touch!)
book_leaf_l = rig.ellipse_path(232, 382, 4.5, 7.0, rot_deg=-25)
book_leaf_r = rig.ellipse_path(276, 382, 4.5, 7.0, rot_deg=25)

# Cute animated turning page sliver (pivots gently across the top of the open book once per loop!)
turning_page = rig.path_from_cubics((254, 371), [
    ((266, 361), (280, 355), (292, 356)),
    ((292, 362), (292, 366), (291, 368)),
    ((279, 367), (266, 370), (254, 374)),
], closed=True)

# Arms curving gently inward to hold the left & right edges of the little book!
arm_left_read = rig.path_from_cubics((178, 326), [
    ((162, 344), (166, 374), (206, 381)),
], closed=False)
hand_left_read = rig.ellipse_path(210, 381, 8.8, 9.2, rot_deg=10)

arm_right_read = rig.path_from_cubics((328, 326), [
    ((344, 344), (340, 374), (302, 381)),
], closed=False)
hand_right_read = rig.ellipse_path(298, 381, 8.8, 9.2, rot_deg=-10)

# Cozy reading face: cute round eyes looking gently DOWN at the book + scanning slowly left-to-right!
# We separate pupils/eyes cleanly so eyes glance down-left -> down-right while reading!
eye_l_read = rig.ellipse_path(226, 330, 10.6, 10.6)
eye_l_sh = rig.ellipse_path(229.0, 326.8, 3.0, 3.0)
eye_r_read = rig.ellipse_path(282, 330, 10.6, 10.6)
eye_r_sh = rig.ellipse_path(285.0, 326.8, 3.0, 3.0)
# Subtle gentle eyelid curve on top of eyes (relaxed focused reading look!)
lid_l = rig.path_from_cubics((214, 323), [((220, 320), (232, 320), (238, 323))], closed=False)
lid_r = rig.path_from_cubics((270, 323), [((276, 320), (288, 320), (294, 323))], closed=False)

mouth_read = rig.path_from_cubics((247, 345), [((250, 350), (258, 350), (261, 345))], closed=False)
cheek_l = rig.ellipse_path(209, 340, 7.8, 4.4)
cheek_r = rig.ellipse_path(299, 340, 7.8, 4.4)

# ==============================================================================
# BUILD LOTTIE ANIMATION: kaktu_sombra.json (3.6s @ 30fps, 108 frames!)
# ==============================================================================
def build_lottie_sombra():
    op = 108  # 3.6s calm cozy reading loop

    # Subtle cozy breathing & gentle lean toward the lamp light while reading
    body_rot = rig.kf_1d([
        (0,   -2.2),
        (36,  -0.6),
        (72,  -2.6),
        (108, -2.2),
    ])
    body_scale = rig.kf_vec([
        (0,   [100.0, 100.0]),
        (36,  [99.2, 101.4]),
        (72,  [100.4, 99.6]),
        (108, [100.0, 100.0]),
    ])

    # Eyes glance gently down-left -> down-right as Mandu reads the book + calm blink!
    eyes_pos = rig.kf_vec([
        (0,   [252, 332]),   # reading left page
        (46,  [256, 332]),   # reading across to right page
        (58,  [252, 332]),   # glances back to left after page turn!
        (96,  [255, 332]),
        (108, [252, 332]),
    ], is_pos=True)
    eyes_scale = rig.kf_vec([
        (0,   [100, 100]),
        (40,  [100, 100]),
        (43,  [104, 12]),    # cozy blink!
        (46,  [100, 100]),
        (88,  [100, 100]),
        (91,  [104, 12]),    # second calm blink!
        (94,  [100, 100]),
        (108, [100, 100]),
    ])

    # Book gently bobs with breathing
    book_pos = rig.kf_vec([
        (0,   [254, 384]),
        (36,  [254, 381]),
        (72,  [254, 385]),
        (108, [254, 384]),
    ], is_pos=True)

    # Turning page animation around frames 48..62 (flips smoothly from right page to left page: scale X +100% -> -100%!)
    page_scale = rig.kf_vec([
        (0,   [100, 100]),
        (47,  [100, 100]),
        (55,  [0,   112]),
        (63,  [-100, 100]),
        (64,  [100, 100]),
        (108, [100, 100]),
    ])
    page_op = rig.kf_1d([
        (0,   0),
        (46,  0),
        (48,  100),
        (62,  100),
        (64,  0),
        (108, 0),
    ])

    # Daisy flower very soft calm nod
    daisy_rot = rig.kf_1d([(0, -3.5), (42, 2.0), (80, -4.0), (108, -3.5)])

    # Dim reading lamp warm glow pulsing very softly (like a gentle low-wattage cozy bulb!)
    cone_op = rig.kf_1d([
        (0,   15),
        (36,  23),
        (72,  14),
        (108, 15),
    ])
    halo_op = rig.kf_1d([
        (0,   28),
        (36,  42),
        (72,  26),
        (108, 28),
    ])

    layers = [
        # 1. Soft dim lamp light cone (subtle warm wash gently touching the reading corner, 14-23% opacity!)
        rig.make_layer(1, "luz_fraca_cone", op, [
            rig.shape_fill(lamp_cone, C_DIM_LIGHT, 100, nm="cone"),
        ], anchor=(140, 320), opacity=cone_op),

        # 2. MANDU READING IN FOREGROUND (86% scale grounded at (286, 466), child of ind=19 & ind=20)
        # 2a. Little open book + hands gripping edges (IN FRONT of pot lower belly!)
        rig.make_layer(2, "maos_segurando_livro", op, [
            rig.shape_fill(hand_left_read, rig.C_INK, nm="hl"),
            rig.shape_fill(hand_right_read, rig.C_INK, nm="hr"),
        ], anchor=(254, 381), parent=19),
        rig.make_layer(3, "pagina_virando", op, [
            rig.shape_fill(turning_page, C_BOOK_PAGE, nm="tp_fl"),
            rig.shape_stroke(turning_page, rig.C_INK, 2.8, nm="tp_st"),
        ], anchor=(254, 372), scale=page_scale, opacity=page_op, parent=19),
        rig.make_layer(4, "livrinho", op, [
            rig.shape_fill(book_pages_l, C_BOOK_PAGE, nm="bpl_fl"),
            rig.shape_stroke(book_pages_l, rig.C_INK, 2.8, nm="bpl_st"),
            rig.shape_fill(book_pages_r, C_BOOK_PAGE, nm="bpr_fl"),
            rig.shape_stroke(book_pages_r, rig.C_INK, 2.8, nm="bpr_st"),
            rig.shape_fill(book_cover_l, C_BOOK_COVER, nm="bcl_fl"),
            rig.shape_stroke(book_cover_l, rig.C_INK, 3.6, nm="bcl_st"),
            rig.shape_fill(book_cover_r, C_BOOK_COVER, nm="bcr_fl"),
            rig.shape_stroke(book_cover_r, rig.C_INK, 3.6, nm="bcr_st"),
            rig.shape_fill(book_leaf_l, rig.C_TEAL, 85, nm="bll"),
            rig.shape_fill(book_leaf_r, rig.C_TEAL, 85, nm="blr"),
        ], anchor=(254, 384), pos=book_pos, parent=19),

        # 2b. Daisy flower & reading face
        rig.make_layer(5, "flor", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, parent=19),
        rig.make_layer(6, "olhos_lendo", op, [
            rig.shape_fill(eye_l_read, rig.C_INK, nm="el"),
            rig.shape_fill(eye_l_sh, rig.C_WHITE, nm="els"),
            rig.shape_fill(eye_r_read, rig.C_INK, nm="er"),
            rig.shape_fill(eye_r_sh, rig.C_WHITE, nm="ers"),
        ], anchor=(254, 330), pos=eyes_pos, scale=eyes_scale, parent=19),
        rig.make_layer(7, "sorriso_e_bochechas", op, [
            rig.shape_fill(cheek_l, C_CHEEK, 48, nm="cl"),
            rig.shape_fill(cheek_r, C_CHEEK, 48, nm="cr"),
            rig.shape_stroke(lid_l, rig.C_INK, 2.6, nm="llid"),
            rig.shape_stroke(lid_r, rig.C_INK, 2.6, nm="rlid"),
            rig.shape_stroke(mouth_read, rig.C_INK, 4.0, nm="mr"),
        ], anchor=(254, 342), parent=19),

        # 2c. Exact Mandu Core (Pot rim + Cactus + Pot body)
        rig.make_layer(8, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=19),
        rig.make_layer(9, "cacto", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=19),
        rig.make_layer(10, "vaso", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=19),

        # 2d. Arms curving forward to hold the book
        rig.make_layer(11, "bracos_lendo", op, [
            rig.shape_stroke(arm_left_read, rig.C_INK, 6.0, nm="al"),
            rig.shape_stroke(arm_right_read, rig.C_INK, 6.0, nm="ar"),
        ], anchor=(254, 350), parent=19),

        # 2e. Standing legs & ground shadow
        rig.make_layer(12, "pernas", op, rig.SHAPES_LEGS_STAND, anchor=(256, 446), parent=20),
        rig.make_layer(13, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456), pos=(MASCOT_GROUND_X, 474), scale=(86, 86)),

        # 3. COMPACT MINIMALIST READING LAMP (cleanly on left side, lightweight!)
        rig.make_layer(14, "luminaria_cupula", op, [
            rig.shape_fill(lamp_bulb, C_BULB, nm="bulb_fl"),
            rig.shape_stroke(lamp_bulb, rig.C_INK, 2.6, nm="bulb_st"),
            rig.shape_fill(lamp_shade, C_LAMP_SHADE, nm="sh_fl"),
            rig.shape_stroke(lamp_shade, rig.C_INK, 4.2, nm="sh_st"),
        ], anchor=(118, 240)),
        rig.make_layer(15, "luminaria_halo", op, [
            rig.shape_fill(lamp_halo, C_BULB, 100, nm="halo"),
        ], anchor=(124, 256), opacity=halo_op),
        rig.make_layer(16, "luminaria_haste", op, [
            rig.shape_stroke(lamp_stem, rig.C_INK, 7.2, nm="st_out"),
            rig.shape_stroke(lamp_stem, C_LAMP_STAND, 3.4, nm="st_in"),
            rig.shape_fill(lamp_base, C_LAMP_STAND, nm="bs_fl"),
            rig.shape_stroke(lamp_base, rig.C_INK, 3.8, nm="bs_st"),
        ], anchor=(72, 460)),
        rig.make_layer(17, "sombra_luminaria", op, [
            rig.shape_fill(rig.ellipse_path(72, 465, 28, 6), rig.C_SHADOW, 12, nm="lsh"),
        ], anchor=(72, 465)),

        # Null hierarchy for Mandu
        rig.make_null(19, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, scale=body_scale, parent=20),
        rig.make_null(20, "mascote_root", op, anchor=(254, 446), pos=(MASCOT_GROUND_X, MASCOT_GROUND_Y), scale=(MASCOT_SCALE, MASCOT_SCALE)),
    ]

    return {
        "v": "5.12.2", "fr": 30, "ip": 0, "op": op, "w": 512, "h": 512,
        "nm": "Kaktu_Mascote_Sombra", "ddd": 0, "assets": [], "layers": layers,
    }

sh_data = build_lottie_sombra()
with open(LOTTIE_SHADE, "w", encoding="utf-8") as f:
    json.dump(sh_data, f, separators=(",", ":"))

inds = {l["ind"] for l in sh_data["layers"]}
for l in sh_data["layers"]:
    if "parent" in l:
        assert l["parent"] in inds
    for k in ["ind", "ty", "nm", "ks", "ip", "op", "st", "sr"]:
        assert k in l
    for k in ["o", "r", "p", "a", "s"]:
        assert k in l["ks"]

print(f"Wrote {LOTTIE_SHADE} ({os.path.getsize(LOTTIE_SHADE):,} bytes) - VALID! layers={len(sh_data['layers'])}, assets=0")
rig.render_lottie_strip(sh_data, [0, 36, 43, 55, 72], os.path.join(VERIFY_DIR, "lottie_sombra_strip.png"))
print("Rendered real lottie-web verification strip!")
