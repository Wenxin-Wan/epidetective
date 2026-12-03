"""The body of the body figure: a person standing in the anatomical position (arms a little away from the trunk,
palms forward, feet slightly apart) with true proportions, about 7.5 heads tall. Drawn by curves for this site;
no picture was traced. One neutral figure: it has no sex characteristics.

Coordinates: x = 0 on the midline, y = 0 at the top of the head, 480 at the floor (the toes reach 484).
Landmarks: chin 62, shoulders 86 to 106, armpit 128, lower end of the lungs 150, waist 190, hips 230, crotch 252,
knees 342, ankles 454. body_figure.py draws it and sets the labels.

ORGANS: (key, kind, path, mirrored). The key is what a mark's anchor may light up; kind "f" is a filled shape,
"s" with a width is a tube. ANCHORS: where a mark sits (the viewer's right side where organs are paired).
"""
S = 0.76                    # scale to the viewBox
SOLE = 485                  # lowest point of the drawing
DOT = (5.6, 3.8)            # radius of a mark: the job itself, an agent in the job

# half of the silhouette, from the top of the head round the arm and down the leg to the inner thigh
HALF = [
 [12.5, 1, 22, 10, 22, 25], [22, 35, 20.5, 43, 17, 49.5], [16, 53, 15, 56, 15, 60], [15, 66, 15, 71, 17, 75],
 [24, 80, 38, 82, 49, 86], [57, 88.5, 63, 95, 64, 106], [65, 124, 67, 150, 68.5, 172], [69.5, 182, 73.5, 190, 74.5, 202],
 [76, 218, 79.5, 236, 81, 249], [83.5, 253, 91, 261, 96, 271], [98.5, 276.5, 97.5, 282, 94.5, 281.2], [92.5, 280.6, 92, 275, 91, 272],
 [92.3, 281, 92.6, 292, 91.2, 299.5], [90, 304.5, 82.5, 305.5, 80.3, 300], [77.5, 290, 71.5, 274, 69.5, 262], [68.5, 257, 68, 252, 68.2, 249],
 [66, 234, 59, 218, 54.5, 200], [53, 192, 52, 184, 51.5, 176], [50, 160, 47.5, 142, 44.5, 128], [44.5, 136, 44, 146, 43, 156],
 [42, 168, 39, 176, 39, 190], [39, 204, 46, 214, 47.5, 230], [48.5, 242, 49, 260, 47, 278], [44.5, 302, 35, 322, 32.5, 342],
 [31.5, 352, 35.5, 362, 35.5, 378], [35.5, 402, 27.5, 430, 26, 454], [25.5, 460, 33, 466, 34.5, 474], [36, 480.5, 30, 484, 22, 484],
 [14, 484, 8, 482.5, 7.5, 476], [7.2, 469, 10.5, 462, 10.5, 454], [10, 432, 3.5, 408, 3.5, 384], [3.5, 368, 7.5, 357, 7.5, 344],
 [6.5, 320, 3.5, 290, 3, 264]]
CROTCH = 252
EAR = "M21 27C25.5 24.5 27.5 30 26.5 36C25.5 41.5 22.5 43.5 20 41Z"
# form lines: (path, mirrored)
FORM = [
 ("M-17 49.5C-14 57 -8 62.5 0 63C8 62.5 14 57 17 49.5", False),          # jaw
 ("M5 31C7 29.4 10.5 29.4 12.5 31", True),                                # eyes
 ("M-3 42.5C-1.5 44.3 1.5 44.3 3 42.5", False),                           # nose
 ("M-6 52.3C-2 53.8 2 53.8 6 52.3", False),                               # mouth
 ("M4 88.5C14 86 30 84.3 46 86.8", True),                                 # collarbone
 ("M44.5 128C45.3 118 47 108 50.5 100", True),                            # front of the armpit
 ("M53.5 178C57 180.3 62 180.3 66 178", True),                            # elbow
 ("M69.5 250.5C73 252 77 252 80.3 250.5", True),                          # wrist
 ("M91 272C89 267.5 87.5 263 86.5 258.5", True),                              # ball of the thumb
 ("M82.8 302.6L80.8 287.5M86.2 303.8L85 288M89.2 302.6L88.6 289", True),      # fingers
 ("M11.5 336C13.5 329.5 25.5 329.5 27.5 336M13.5 346C16 350.5 23 350.5 25.5 346", True),   # kneecap
 ("M13 479.5V483M17.5 480.2V483.8M22 480.4V484M26.5 480V483.6M30.5 478.6V482", True),               # toes
]
ORGANS = [
 ("kidney", "f", "M32 184C27 179 21 182 21 193C21 205 27 211 31 208C35 204 36 189 32 184Z", True),
 ("colon", "s6.5", "M-31 236L-31 214Q-31 206 -23 206L23 206Q31 206 31 214L31 228Q31 238 21 241Q11 243 7 247", False),
 ("rectum", "s5", "M7 246C4 249 1 251 0 254", False),
 ("panc", "f", "M-9 190C-2 185 13 187 28 194C31 198 27 201 21 200C9 199 -2 201 -9 197Z", False),
 ("liver", "f", "M-41 156C-28 150 -8 152 10 160C7 172 -6 182 -23 182C-36 181 -44 170 -41 156Z", False),
 ("bile", "f", "M-13 178C-17 182 -16 189 -11 190C-7 190 -6 184 -9 178Z", False),
 ("stomach", "f", "M12 156C24 151 37 160 35 176C33 190 20 193 12 186C8 181 17 178 16 171C15 166 8 166 12 156Z", False),
 ("eso", "s3", "M2 86C3 110 6 134 11 153", False),
 ("lung", "f", "M-6 98C-17 90 -36 100 -39.5 126C-41.5 142 -37 152 -25 150C-14 148 -7 140 -6 126Z", False),
 ("lung", "f", "M6 98C17 90 36 100 39.5 126C41.5 142 37 152 25 150C17 149 11 146 9 141C14 134 12 122 6 116Z", False),
 ("thyroid", "f", "M-9 78C-9 75.5 -4.5 75.5 -2.2 78.5L2.2 78.5C4.5 75.5 9 75.5 9 78C9.8 82.5 6.8 85.5 4.5 84.8C2.2 84 1.5 81.8 0 81.8C-1.5 81.8 -2.2 84 -4.5 84.8C-6.8 85.5 -9.8 82.5 -9 78Z", False),
 ("brain", "f", "M-15.5 19C-16.5 8 -8 4 0 4C8 4 16.5 8 15.5 19C15.5 25 8 27.5 0 27.5C-8 27.5 -15.5 25 -15.5 19Z", False),
 ("bladder", "f", "M-8 234C-8 229 8 229 8 234C8 243 4 248 0 248C-4 248 -8 243 -8 234Z", False),
]
TRACHEA = "M0 85V112M0 112L-11 122M0 112L11 122"
ANCHORS = {
 "brain": (4, 15), "eye": (8.5, 31), "nose": (0, 40), "npx": (3, 46), "mouth": (0, 53), "saliv": (16, 46),
 "throat": (0, 62), "larynx": (0, 71), "thyroid": (6, 80), "lymph": (48, 114), "breast": (30, 133),
 "eso": (5, 118), "lung": (21, 122), "pleura": (37.5, 146), "liver": (-18, 167), "stomach": (25, 172),
 "bile": (-12, 185), "panc": (14, 194), "kidney": (28.5, 196), "skin": (66, 214), "colon": (31, 222),
 "ovary": (17, 231), "bladder": (0, 238), "cervix": (0, 246), "prostate": (0, 249), "rectum": (4, 250),
 "anus": (0, 255), "vagina": (0, 251), "vulva": (0, 257), "penis": (0, 258), "testis": (6, 263),
 "blood": (27, 302), "bone": (20, 400),
}
