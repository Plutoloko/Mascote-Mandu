import json
import math
import os
import sys

sys.path.insert(0, r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch")
import build_kaktu_lottie as rig

OUT_PROJECT = rig.OUT_PROJECT
VERIFY_DIR = rig.VERIFY_DIR
LOTTIE_REPOT = os.path.join(OUT_PROJECT, "kaktu_troca_vaso.json")

C_SWEAT = "#86D5F4"
C_CHEEK = "#F2846E"
C_CRACK_HI = "#F9BE95"

# Mascot root at 82% scale centered at (256, 466) -> generous margin for chubby growth on all sides!
MASCOT_SCALE = 82.0
MASCOT_GROUND_X = 256.0
MASCOT_GROUND_Y = 466.0

# ==============================================================================
# NEW VECTOR SHAPES FOR "TROCA DE VASO" (Cracks, Flying Chips, Impact Lines, Shy Face!)
# ==============================================================================

# 1. CARTOON ZIGZAG CRACKS ON THE TERRACOTTA POT (clearly visible left & right without blocking face!)
# Crack 1: starts right on the left pot rim edge (192, 256) and zigzags down through rim & upper-left pot body!
crack_1 = rig.poly_path([
    (194, 256), (188, 272), (198, 286), (188, 304), (200, 322), (194, 336)
], closed=False)
crack_1_branch = rig.poly_path([
    (198, 286), (210, 296), (216, 306)
], closed=False)

# Crack 2: starts on the right side of the pot rim (326, 260) and zigzags down the right wall!
crack_2 = rig.poly_path([
    (326, 258), (318, 276), (326, 294), (314, 314), (322, 332), (312, 350)
], closed=False)
crack_2_branch = rig.poly_path([
    (314, 314), (302, 322)
], closed=False)

# Crack 3: small cute bottom-right hairline crack
crack_3 = rig.poly_path([
    (298, 396), (294, 382), (302, 372)
], closed=False)

# 2. TINY FLYING TERRACOTTA CHIPS (pop out cleanly from the cracks when pot cracks!)
chip_1 = rig.poly_path([(178, 286), (188, 280), (190, 292), (181, 295)], closed=True)
chip_2 = rig.poly_path([(328, 296), (338, 290), (340, 302), (330, 304)], closed=True)
chip_3 = rig.poly_path([(322, 338), (330, 334), (332, 343), (324, 344)], closed=True)

# 3. CARTOON "POP / PRESSURE" MOTION LINES AROUND THE TIGHT POT!
pop_l1 = rig.poly_path([(146, 268), (132, 260)], closed=False)
pop_l2 = rig.poly_path([(144, 288), (128, 288)], closed=False)
pop_l3 = rig.poly_path([(150, 308), (136, 316)], closed=False)

pop_r1 = rig.poly_path([(362, 268), (376, 260)], closed=False)
pop_r2 = rig.poly_path([(364, 288), (380, 288)], closed=False)
pop_r3 = rig.poly_path([(358, 308), (372, 316)], closed=False)

# 4. ARMS HOLDING THE TIGHT POT (squeezing/hugging the pot rim nervously when it cracks!)
arm_left_tight = rig.path_from_cubics((176, 328), [
    ((150, 336), (144, 354), (162, 368)),
    ((172, 376), (184, 378), (194, 376)),
], closed=False)
hand_left_tight = rig.ellipse_path(195, 375, 8.5, 9.0, rot_deg=15)

arm_right_tight = rig.path_from_cubics((332, 328), [
    ((358, 336), (364, 354), (346, 368)),
    ((336, 376), (324, 378), (314, 376)),
], closed=False)
hand_right_tight = rig.ellipse_path(313, 375, 8.5, 9.0, rot_deg=-15)

# 5. EXPRESSIONS:
# 5a) Relaxed cute neutral face (frames 0..38) -> uses rig.SHAPES_FACE_NEUTRAL_EYES + MOUTH
# 5b) Shy / embarrassed "Oops I outgrew my pot!" face (😅) (frames 39..106):
#     Cute wide/slightly sheepish eyebrows + glossy eyes + awkward wavy/nervous smile + rosy cheeks + sweat drop!
brow_l_shy = rig.path_from_cubics((213, 315), [((219, 313), (226, 310), (232, 307))], closed=False)
brow_r_shy = rig.path_from_cubics((295, 315), [((289, 313), (282, 310), (276, 307))], closed=False)
eye_l_wide = rig.ellipse_path(225, 329, 11.8, 11.8)
eye_l_wsh1 = rig.ellipse_path(228.8, 325.0, 3.8, 3.8)
eye_r_wide = rig.ellipse_path(283, 329, 11.8, 11.8)
eye_r_wsh1 = rig.ellipse_path(286.8, 325.0, 3.8, 3.8)
# Cute sheepish "eek!" grin (wavy-rounded awkward smile!)
mouth_sheepish = rig.path_from_cubics((241, 349), [
    ((246, 344), (251, 351), (254, 348)),
    ((257, 345), (262, 351), (267, 346)),
], closed=False)
cheek_l = rig.ellipse_path(208, 342, 8.8, 5.0)
cheek_r = rig.ellipse_path(300, 342, 8.8, 5.0)

def drop_path(cx, cy, w=11.0, h=16.5):
    return rig.path_from_cubics((cx, cy - h * 0.62), [
        ((cx + w * 0.35, cy - h * 0.15), (cx + w * 0.62, cy + h * 0.08), (cx + w * 0.56, cy + h * 0.28)),
        ((cx + w * 0.48, cy + h * 0.54), (cx - w * 0.48, cy + h * 0.54), (cx - w * 0.56, cy + h * 0.28)),
        ((cx - w * 0.62, cy + h * 0.08), (cx - w * 0.35, cy - h * 0.15), (cx, cy - h * 0.62)),
    ], closed=True)

sweat_drop = drop_path(206, 300, w=10.8, h=16.0)
sweat_shine = rig.ellipse_path(203.6, 302, 1.5, 2.7, rot_deg=-14)

# ==============================================================================
# BUILD LOTTIE ANIMATION: kaktu_troca_vaso.json (4.0s @ 30fps, 120 frames!)
# ==============================================================================
def build_lottie_troca_vaso():
    op = 120  # 4.0s hilarious & cute seamless loop

    # 1. CACTUS GROWTH & CHUBBINESS! (Anchored at soil base (254, 250) so he swells UP & WIDE right out of the pot!)
    # Frames 0..20: normal (100, 100)
    # Frames 20..36: first cute chubby puff! (114, 110)
    # Frames 36..52: SECOND BIG CHUBBY PUFF! (128, 120) -> CRACK!!
    # Frames 52..100: stays adorably chubby & tight in the cracked pot (gentle nervous wiggle)
    # Frames 100..116: shrinks cleanly back to (100, 100) for seamless loop!
    cactus_scale = rig.kf_vec([
        (0,   [100.0, 100.0]),
        (18,  [100.0, 100.0]),
        (28,  [116.0, 111.0]),   # Puff 1!
        (34,  [112.0, 108.0]),   # little bounce settle
        (48,  [130.0, 121.0]),   # Puff 2 — SUPER CHUBBY!!
        (54,  [124.0, 117.0]),   # juicy elastic settle right on CRACK!
        (74,  [126.0, 118.5]),   # breathing while chubby
        (96,  [124.0, 117.0]),
        (114, [100.0, 100.0]),
        (120, [100.0, 100.0]),
    ])

    # 2. POT BULGING & TREMBLING UNDER PRESSURE!
    pot_scale = rig.kf_vec([
        (0,   [100.0, 100.0]),
        (18,  [100.0, 100.0]),
        (28,  [104.5,  98.0]),   # starts stretching wide!
        (46,  [109.5,  95.5]),   # MAXIMUM TIGHTNESS right before crack!
        (51,  [112.0,  94.5]),   # POP / CRACK bulge!
        (57,  [107.0,  96.5]),
        (96,  [107.0,  96.5]),
        (114, [100.0, 100.0]),
        (120, [100.0, 100.0]),
    ])

    # Nervous little shiver right as the pot reaches max tightness & cracks (frames 40..58)!
    body_rot = rig.kf_1d([
        (0,    0.0),
        (20,   0.0),
        (28,  -1.8),
        (36,   1.6),
        (42,  -2.4),
        (45,   2.4),
        (48,  -2.8),   # trembling under pressure!
        (51,   3.0),   # CRACK!!
        (56,  -1.8),
        (64,   1.2),
        (82,  -1.2),
        (100,  0.6),
        (114,  0.0),
        (120,  0.0),
    ])

    # 3. CRACKS APPEAR SHARPLY ON THE POT RIGHT AT FRAME 50!
    crack_op = rig.kf_1d([
        (0,   0),
        (48,  0),
        (50,  100),   # SNAP! Cracks appear!
        (98,  100),
        (106, 0),
        (120, 0),
    ])

    # 4. FLYING TERRACOTTA CHIPS POP OUTWARD AT FRAME 50..70!
    chip1_pos = rig.kf_vec([(0,[184,288]),(49,[184,288]),(58,[142,262]),(70,[124,296]),(120,[184,288])], is_pos=True)
    chip1_rot = rig.kf_1d([(0,0),(49,0),(70,-120),(120,0)])
    chip2_pos = rig.kf_vec([(0,[334,298]),(49,[334,298]),(58,[376,270]),(70,[394,306]),(120,[334,298])], is_pos=True)
    chip2_rot = rig.kf_1d([(0,0),(49,0),(70,130),(120,0)])
    chip3_pos = rig.kf_vec([(0,[326,338]),(49,[326,338]),(59,[364,332]),(70,[380,364]),(120,[326,338])], is_pos=True)
    chip3_rot = rig.kf_1d([(0,0),(49,0),(70,95),(120,0)])
    chips_op  = rig.kf_1d([(0,0),(49,0),(51,100),(63,100),(71,0),(120,0)])

    # 5. CARTOON "CRACK / POP!" IMPACT LINES FLASH BRIEFLY AT FRAMES 50..62!
    pop_op = rig.kf_1d([(0,0),(49,0),(51,100),(58,100),(64,0),(120,0)])
    pop_scale = rig.kf_vec([(0,[80,80]),(49,[80,80]),(54,[108,108]),(64,[118,118]),(120,[80,80])])

    # 6. EXPRESSIONS: Happy neutral (0..46) -> Shy / embarrassed "oops!" (47..105) -> Neutral (106..120)
    neut_op = rig.kf_1d([(0,100),(46,100),(48,0),(105,0),(108,100),(120,100)])
    shy_op  = rig.kf_1d([(0,0),(46,0),(48,100),(105,100),(108,0),(120,0)])

    # Cute sweat drop slides nervously after crack (frames 52..96)!
    sweat_pos = rig.kf_vec([(0,[206,294]),(52,[206,294]),(90,[206,326]),(98,[206,330]),(120,[206,294])], is_pos=True)
    sweat_op  = rig.kf_1d([(0,0),(51,0),(56,100),(86,100),(96,0),(120,0)])

    # Daisy flower tilts cutely as cactus puffs up!
    daisy_rot = rig.kf_1d([(0,0),(28,8),(51,-10),(62,5),(96,2),(114,0),(120,0)])

    # Ground shadow widens slightly as pot bulges!
    gsh_scale = rig.kf_vec([(0,[82,82]),(20,[82,82]),(51,[96,86]),(96,[94,86]),(114,[82,82]),(120,[82,82])])

    # Layer stack (index 0 = FRONT/TOP):
    # Hierarchy:
    #   ind=20: mascote_root (82% grounded at (256, 466))
    #     ind=19: corpo_ctrl (pot base pivot (254, 396), trembled/bulged, child of 20)
    #       ind=18: cacto_ctrl (soil base pivot (254, 250), CHUBBY GROWTH, child of 19!)
    #       ind=17: vaso_ctrl  (pot center pivot (254, 340), TIGHT BULGE, child of 19!)
    layers = [
        # 1. Cartoon "POP!" impact burst lines around pot rim (front)
        rig.make_layer(1, "linhas_impacto", op, [
            rig.shape_stroke(pop_l1, rig.C_INK, 4.2, nm="pl1"),
            rig.shape_stroke(pop_l2, rig.C_INK, 4.2, nm="pl2"),
            rig.shape_stroke(pop_l3, rig.C_INK, 4.2, nm="pl3"),
            rig.shape_stroke(pop_r1, rig.C_INK, 4.2, nm="pr1"),
            rig.shape_stroke(pop_r2, rig.C_INK, 4.2, nm="pr2"),
            rig.shape_stroke(pop_r3, rig.C_INK, 4.2, nm="pr3"),
        ], anchor=(254, 288), scale=pop_scale, opacity=pop_op, parent=19),

        # 2. Tiny flying terracotta chips!
        rig.make_layer(2, "lasca_1", op, [
            rig.shape_fill(chip_1, rig.C_POT, nm="c1f"),
            rig.shape_stroke(chip_1, rig.C_INK, 3.0, nm="c1s"),
        ], anchor=(184, 288), pos=chip1_pos, rot=chip1_rot, opacity=chips_op, parent=19),
        rig.make_layer(3, "lasca_2", op, [
            rig.shape_fill(chip_2, rig.C_POT, nm="c2f"),
            rig.shape_stroke(chip_2, rig.C_INK, 3.0, nm="c2s"),
        ], anchor=(334, 298), pos=chip2_pos, rot=chip2_rot, opacity=chips_op, parent=19),
        rig.make_layer(4, "lasca_3", op, [
            rig.shape_fill(chip_3, rig.C_POT_SH, nm="c3f"),
            rig.shape_stroke(chip_3, rig.C_INK, 2.8, nm="c3s"),
        ], anchor=(326, 338), pos=chip3_pos, rot=chip3_rot, opacity=chips_op, parent=19),

        # 3. Daisy flower (parented to CHUBBY cacto_ctrl ind=18 so it rides the growth 100% locked!)
        rig.make_layer(5, "flor", op, rig.SHAPES_DAISY, anchor=(rig.DAISY_CX, rig.DAISY_CY), rot=daisy_rot, parent=18),

        # 4. Nervous sweat drop on pot cheek (child of vaso_ctrl ind=17)
        rig.make_layer(6, "gota_suor", op, [
            rig.shape_fill(sweat_drop, C_SWEAT, nm="sf"),
            rig.shape_fill(sweat_shine, rig.C_WHITE, 85, nm="sh"),
            rig.shape_stroke(sweat_drop, rig.C_INK, 2.4, nm="ss"),
        ], anchor=(206, 300), pos=sweat_pos, opacity=sweat_op, parent=17),

        # 5. Zigzag Pot Cracks (child of vaso_ctrl ind=17, right on top of pot & rim!)
        rig.make_layer(7, "rachaduras_vaso", op, [
            rig.shape_stroke(crack_1, C_CRACK_HI, 6.2, 70, nm="c1_hi"),
            rig.shape_stroke(crack_1, rig.C_INK, 3.6, nm="c1"),
            rig.shape_stroke(crack_1_branch, rig.C_INK, 2.8, nm="c1b"),
            rig.shape_stroke(crack_2, C_CRACK_HI, 6.2, 70, nm="c2_hi"),
            rig.shape_stroke(crack_2, rig.C_INK, 3.6, nm="c2"),
            rig.shape_stroke(crack_2_branch, rig.C_INK, 2.8, nm="c2b"),
            rig.shape_stroke(crack_3, rig.C_INK, 3.0, nm="c3"),
        ], anchor=(254, 340), opacity=crack_op, parent=17),

        # 6. Faces on pot (child of vaso_ctrl ind=17)
        rig.make_layer(8, "rosto_neutro", op, rig.SHAPES_FACE_NEUTRAL_EYES + rig.SHAPES_FACE_NEUTRAL_MOUTH, anchor=(254, 336), opacity=neut_op, parent=17),
        rig.make_layer(9, "rosto_apertado_envergonhado", op, [
            rig.shape_fill(cheek_l, C_CHEEK, 60, nm="cl"),
            rig.shape_fill(cheek_r, C_CHEEK, 60, nm="cr"),
            rig.shape_stroke(brow_l_shy, rig.C_INK, 3.6, nm="bl"),
            rig.shape_stroke(brow_r_shy, rig.C_INK, 3.6, nm="br"),
            rig.shape_fill(eye_l_wide, rig.C_INK, nm="el"),
            rig.shape_fill(eye_l_wsh1, rig.C_WHITE, nm="els"),
            rig.shape_fill(eye_r_wide, rig.C_INK, nm="er"),
            rig.shape_fill(eye_r_wsh1, rig.C_WHITE, nm="ers"),
            rig.shape_stroke(mouth_sheepish, rig.C_INK, 4.0, nm="ms"),
        ], anchor=(254, 336), opacity=shy_op, parent=17),

        # 7. Pot Rim (child of vaso_ctrl ind=17 — sits cleanly in front of growing cactus base!)
        rig.make_layer(10, "vaso_borda", op, rig.SHAPES_POT_RIM, anchor=(254, 270), parent=17),

        # 8. GROWING CHUBBY CACTUS! (child of cacto_ctrl ind=18!)
        rig.make_layer(11, "cacto_crescendo", op, rig.SHAPES_CACTUS, anchor=(254, 240), parent=18),

        # 9. Pot Body + Soil (child of vaso_ctrl ind=17)
        rig.make_layer(12, "vaso_corpo", op, rig.SHAPES_POT_BACK, anchor=(254, 340), parent=17),

        # 10. Tight little arms hugging the bulging pot! (child of vaso_ctrl ind=17)
        rig.make_layer(13, "bracos_apertados", op, [
            rig.shape_stroke(arm_left_tight, rig.C_INK, 6.0, nm="al"),
            rig.shape_fill(hand_left_tight, rig.C_INK, nm="hl"),
            rig.shape_stroke(arm_right_tight, rig.C_INK, 6.0, nm="ar"),
            rig.shape_fill(hand_right_tight, rig.C_INK, nm="hr"),
        ], anchor=(254, 350), parent=17),

        # 11. Grounded legs & shadow
        rig.make_layer(14, "pernas", op, rig.SHAPES_LEGS_STAND, anchor=(256, 446), parent=20),
        rig.make_layer(15, "sombra_chao", op, rig.SHAPES_GROUND_SHADOW, anchor=(256, 456), pos=(MASCOT_GROUND_X, 474), scale=gsh_scale),

        # Null Hierarchy Controllers
        rig.make_null(17, "vaso_ctrl", op, anchor=(254, 340), scale=pot_scale, parent=19),
        rig.make_null(18, "cacto_ctrl", op, anchor=(254, 250), scale=cactus_scale, parent=19),
        rig.make_null(19, "corpo_ctrl", op, anchor=(254, 396), rot=body_rot, parent=20),
        rig.make_null(20, "mascote_root", op, anchor=(254, 446), pos=(MASCOT_GROUND_X, MASCOT_GROUND_Y), scale=(MASCOT_SCALE, MASCOT_SCALE)),
    ]

    return {
        "v": "5.12.2", "fr": 30, "ip": 0, "op": op, "w": 512, "h": 512,
        "nm": "Kaktu_Mascote_Troca_Vaso", "ddd": 0, "assets": [], "layers": layers,
    }

repot_data = build_lottie_troca_vaso()
with open(LOTTIE_REPOT, "w", encoding="utf-8") as f:
    json.dump(repot_data, f, separators=(",", ":"))

inds = {l["ind"] for l in repot_data["layers"]}
for l in repot_data["layers"]:
    if "parent" in l:
        assert l["parent"] in inds
    for k in ["ind", "ty", "nm", "ks", "ip", "op", "st", "sr"]:
        assert k in l
    for k in ["o", "r", "p", "a", "s"]:
        assert k in l["ks"]

print(f"Wrote {LOTTIE_REPOT} ({os.path.getsize(LOTTIE_REPOT):,} bytes) - VALID! layers={len(repot_data['layers'])}, assets=0")
rig.render_lottie_strip(repot_data, [0, 28, 48, 55, 76], os.path.join(VERIFY_DIR, "lottie_troca_vaso_strip.png"))
print("Rendered real lottie-web verification strip!")
