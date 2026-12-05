#!/usr/bin/env python3
"""Generates 'Crimson Depths' - a red-themed Geometry Dash 2.2 level with
heavy 3D decoration. Outputs a .gmd file + raw inner level string.
Coordinates: 1 block = 30 units, ground row block centers at y = 15 + 30*row.
"""
import base64
import random

random.seed(42)

OUT_DIR = "/workspace/gd-level"

# ---------------------------------------------------------------- palette
BLOCK = 1          # Black Gradient Square
SLAB = 40          # Black Gradient Single Slab (unused spare)
SPIKE = 8          # Black Gradient Spike (hazard)
FAKE_SPIKE = 191   # Fake Black Spike (deco)
DECO_SPIKES = [18, 19, 20, 21]
SAW_L, SAW_M = 88, 89  # black sawblades (hazards, colorable)
WHEEL_L, WHEEL_M = 137, 138  # spinning wheels (deco)
PILLAR_TOP, PILLAR = 212, 213          # colored pillar squares
BLACK_TILE = 734
CHAIN_TALL = 41
CHAIN_LINK = 498
GEAR_L, GEAR_M, GEAR_S = 678, 679, 680
FIRE_L, FIRE_S1, FIRE_S2 = 920, 923, 924
ROCKS_BG = [1348, 1349, 1350, 1351, 1356, 1357, 1358, 1359, 1360, 1361, 1362]
GLOW_MED = 503
DL_TOP_L, DL_TOP_M, DL_TOP_R = 506, 507, 509
PAD_Y, PAD_P = 35, 140
ORB_Y = 36
PORTAL_CUBE, PORTAL_SHIP = 12, 13
SPEED_2X = 202
COIN = 1329
TRIG_COLOR = 899

# ---------------------------------------------------------------- helpers
objs = []


def o(oid, x, y, rot=0, fy=0, layer=None, zorder=None, scale=None,
      col=None, groups=None):
    s = f"1,{oid},2,{x},3,{y}"
    if fy:
        s += ",5,1"
    if rot:
        s += f",6,{rot}"
    if col is not None:
        s += f",21,{col}"
    if scale is not None:
        s += f",32,{scale}"
    if zorder is not None:
        s += f",25,{zorder}"
    if groups:
        s += ",57," + ".".join(map(str, groups))
    if layer is not None:
        s += f",20,{layer}"
    objs.append(s)


def gy(row):
    return 15 + 30 * row


def floor_run(x0, x1, layer=0):
    """Solid floor row 0 with 3DL top edge."""
    first = True
    for bx in range(x0, x1 + 1, 30):
        o(BLOCK, bx, gy(0), layer=layer)
        dl = DL_TOP_L if first else DL_TOP_M
        o(dl, bx, gy(1), layer=1)
        first = False
    o(DL_TOP_R, x1 + 30, gy(1), layer=1)


def ceil_run(x0, x1, top_row, layer=0):
    """Ceiling whose blocks sit at top_row; 3DL hangs below."""
    first = True
    for bx in range(x0, x1 + 1, 30):
        o(BLOCK, bx, gy(top_row), layer=layer)
        dl = DL_TOP_L if first else DL_TOP_M
        o(dl, bx, gy(top_row - 1), fy=1, layer=1)
        first = False
    o(DL_TOP_R, x1 + 30, gy(top_row - 1), fy=1, layer=1)


def platform(x0, x1, row, layer=0):
    for bx in range(x0, x1 + 1, 30):
        o(BLOCK, bx, gy(row), layer=layer)
        o(DL_TOP_M, bx, gy(row + 1), layer=1)
    o(DL_TOP_L, x0, gy(row + 1), layer=1)
    o(DL_TOP_R, x1 + 30, gy(row + 1), layer=1)


def column(x, row_bottom, height, layer=0):
    """Vertical pillar of blocks with 3DL top (grows upward)."""
    for r in range(row_bottom, row_bottom + height):
        o(BLOCK, x, gy(r), layer=layer)
    o(DL_TOP_M, x, gy(row_bottom + height), layer=1)


def hang_column(x, top_row, depth, layer=0):
    """Column hanging down from ceiling (for ship sections)."""
    for r in range(top_row - depth + 1, top_row + 1):
        o(BLOCK, x, gy(r), layer=layer)
    o(DL_TOP_M, x, gy(top_row - depth), fy=1, layer=1)


def bg_pillar(x, height, layer=4, col=1):
    top = height - 1
    for r in range(0, height):
        oid = PILLAR_TOP if r == top else PILLAR
        o(oid, x, gy(r), layer=layer, zorder=-5, col=col)
    if random.random() < 0.6:
        o(random.choice(DECO_SPIKES), x, gy(height), layer=layer, zorder=-5,
          col=col)


def hang_pillar(x, depth, layer=4):
    """Pillar hanging from the top of the screen (cave ceiling feel)."""
    for r in range(0, depth):
        oid = PILLAR if r < depth - 1 else PILLAR_TOP
        o(oid, x, 285 - 30 * r, fy=1, layer=layer, zorder=-5, col=1)


def silhouette(x, y, scale, layer=6, col=1004):
    o(BLACK_TILE, x, y, layer=layer, zorder=-8, scale=scale, col=col)


def rocks_cluster(x, y, n, layer=6):
    for _ in range(n):
        oid = random.choice(ROCKS_BG)
        o(oid, x + random.randint(-60, 60), y + random.randint(-45, 45),
          rot=random.choice([0, 90, 180, 270]), layer=layer, zorder=-6,
          scale=random.choice([1.0, 1.3, 1.6]))


def glow_run(x0, x1, y, layer=1):
    for bx in range(x0, x1 + 1, 60):
        o(GLOW_MED, bx, y, layer=layer)


# ================================================================ SECTION A
# Cube 1 : x 0 - 3300
floor_run(-60, 3330)

o(SPIKE, 300, gy(0), layer=0)
o(SPIKE, 520, gy(0), layer=0)
o(SPIKE, 760, gy(0), layer=0)
o(SPIKE, 790, gy(0), layer=0)

# platform hop (row 1 is a safe step height)
platform(1020, 1110, 1)
o(SPIKE, 1065, gy(0), layer=0)
o(SPIKE, 1240, gy(0), layer=0)

# yellow pad over a spike bed
o(PAD_Y, 1440, gy(0), layer=0)
for sx in range(1470, 1590, 30):
    o(SPIKE, sx, gy(0), layer=0)

# staircase with 3DL edges
platform(1900, 1960, 1)
platform(1990, 2050, 2)
o(SPIKE, 2110, gy(0), layer=0)
o(SPIKE, 2140, gy(0), layer=0)

# yellow orb over spike bed
o(SPIKE, 2370, gy(0), layer=0)
o(SPIKE, 2400, gy(0), layer=0)
o(SPIKE, 2430, gy(0), layer=0)
o(ORB_Y, 2400, 95, layer=0)

o(SPIKE, 2800, gy(0), layer=0)
o(FAKE_SPIKE, 2830, gy(0), layer=3, zorder=-2)
o(SPIKE, 2900, gy(0), layer=0)
o(SPIKE, 3000, gy(0), layer=0)
o(SPIKE, 3030, gy(0), layer=0)

# coin 1 above the first platform
o(COIN, 1065, gy(4), layer=0)

# section A decor
_x = 120
while _x < 3300:
    bg_pillar(_x, random.randint(4, 10), col=random.choice([1, 1, 1004]))
    _x += random.randint(90, 150)
_x = 400
while _x < 3200:
    hang_pillar(_x + random.randint(-30, 30), random.randint(2, 5))
    _x += random.randint(260, 380)
silhouette(600, gy(5), 3.5)
silhouette(1700, gy(6), 4.5)
silhouette(2650, gy(4), 3.0)
silhouette(1100, gy(6), 5.5, col=1003)
silhouette(2400, gy(7), 6.0, col=1003)
rocks_cluster(900, gy(9), 3)
rocks_cluster(2100, gy(10), 4)
rocks_cluster(2950, gy(9), 3)
rocks_cluster(1500, gy(11), 3)
for dx in range(200, 3300, 260):
    o(random.choice(DECO_SPIKES), dx + random.randint(-30, 30), gy(0),
      layer=3, zorder=-2)
    o(FIRE_S1, dx + 130, gy(0), layer=5, zorder=-3)
o(WHEEL_L, 1330, gy(7), layer=5, zorder=-4)
o(WHEEL_M, 2280, gy(8), layer=5, zorder=-4)
glow_run(120, 3270, gy(1), layer=2)

# ================================================================ SECTION B
# Ship 1 : x 3300 - 6300, corridor rows 1..8 (ceiling blocks at row 9)
o(PORTAL_SHIP, 3300, 45, layer=0)
ceil_run(3330, 6180, 9)
glow_run(3330, 6180, gy(9) - 15, layer=1)

column(3600, 1, 2)
hang_column(3900, 8, 2)
o(SAW_L, 4200, gy(5), layer=0)
column(4500, 1, 3)
hang_column(4800, 8, 3)
o(SAW_M, 5100, 90, layer=0)
o(SAW_M, 5100, 240, layer=0)
column(5400, 1, 4)
hang_column(5400, 8, 2)
o(SPIKE, 5700, gy(0), layer=0)
o(SPIKE, 5850, gy(0), layer=0)
o(SPIKE, 6000, gy(0), layer=0)
o(COIN, 5300, 195, layer=0)  # coin 2 mid-corridor before the tight gap

# ship 1 decor: chains, gears, fire, silhouettes, bg pillars
_x = 3420
while _x < 6200:
    bg_pillar(_x, random.randint(8, 13), col=random.choice([1, 1004]))
    _x += random.randint(120, 200)
for dx in range(3450, 6200, 240):
    o(CHAIN_TALL, dx, gy(7), layer=5, zorder=-4)
    o(CHAIN_LINK, dx, gy(5), layer=5, zorder=-4)
    if random.random() < 0.7:
        o(random.choice([GEAR_L, GEAR_M, GEAR_S]), dx + 120,
          gy(random.randint(2, 7)), layer=5, zorder=-4)
    o(FIRE_L, dx + 60, 30, layer=5, zorder=-3)
silhouette(3700, gy(4), 3.0)
silhouette(4900, gy(6), 4.0)
silhouette(6000, gy(5), 3.5)
silhouette(4300, gy(5), 5.5, col=1003)
silhouette(5500, gy(6), 5.0, col=1003)
rocks_cluster(4300, gy(10), 3)
rocks_cluster(5600, gy(11), 3)

# ================================================================ SECTION C
# Cube 2 : x 6300 - 9600
for _py in range(45, 286, 60):  # stacked so the exit can't be flown past
    o(PORTAL_CUBE, 6300, _py, layer=0)
o(SPIKE, 6600, gy(0), layer=0)
o(SPIKE, 6800, gy(0), layer=0)
o(SPIKE, 6830, gy(0), layer=0)

# pink pad up to a high platform run
o(PAD_P, 7300, gy(0), layer=0)
platform(7360, 7540, 2)
o(SPIKE, 7450, gy(0), layer=0)  # under the platform path, purely visual danger
platform(7570, 7630, 1)
o(SPIKE, 7760, gy(0), layer=0)

# double orb bridge over a long spike bed
for sx in range(7900, 8120, 30):
    o(SPIKE, sx, gy(0), layer=0)
o(ORB_Y, 7930, 95, layer=0)
o(ORB_Y, 8050, 95, layer=0)

# descending steps
platform(8300, 8420, 2)
platform(8450, 8570, 1)
o(SPIKE, 8700, gy(0), layer=0)
o(SPIKE, 8730, gy(0), layer=0)
o(FAKE_SPIKE, 8760, gy(0), layer=3, zorder=-2)
o(SPIKE, 8950, gy(0), layer=0)
o(SPIKE, 9150, gy(0), layer=0)
o(SPIKE, 9330, gy(0), layer=0)
o(SPIKE, 9360, gy(0), layer=0)

# section C decor
_x = 6420
while _x < 9600:
    bg_pillar(_x, random.randint(4, 10), col=random.choice([1, 1, 1004]))
    _x += random.randint(90, 150)
_x = 6800
while _x < 9400:
    hang_pillar(_x + random.randint(-30, 30), random.randint(2, 5))
    _x += random.randint(260, 380)
silhouette(6900, gy(5), 3.2)
silhouette(8000, gy(6), 4.2)
silhouette(9200, gy(4), 3.0)
silhouette(7500, gy(6), 5.5, col=1003)
silhouette(8800, gy(7), 6.0, col=1003)
rocks_cluster(7200, gy(10), 4)
rocks_cluster(8600, gy(9), 3)
rocks_cluster(9450, gy(10), 3)
rocks_cluster(6600, gy(11), 3)
for dx in range(6500, 9600, 260):
    o(random.choice(DECO_SPIKES), dx + random.randint(-30, 30), gy(0),
      layer=3, zorder=-2)
    o(FIRE_S2, dx + 130, gy(0), layer=5, zorder=-3)
o(WHEEL_M, 7800, gy(8), layer=5, zorder=-4)
o(WHEEL_L, 9050, gy(7), layer=5, zorder=-4)
glow_run(6400, 9500, gy(1), layer=2)

# ================================================================ SECTION D
# Ship 2 @2x : x 9600 - 13200, corridor rows 1..9 (ceiling at row 10)
o(SPEED_2X, 9550, 45, layer=0)
o(PORTAL_SHIP, 9650, 45, layer=0)
ceil_run(9680, 13080, 10)
glow_run(9680, 13080, gy(10) - 15, layer=1)

column(10050, 1, 2)
hang_column(10500, 9, 2)
o(SAW_M, 11000, gy(5), layer=0)
o(SAW_M, 11000, gy(8), layer=0)
column(11500, 1, 3)
hang_column(12000, 9, 3)
o(SAW_L, 12550, 90, layer=0)
o(SAW_L, 12550, 255, layer=0)
o(COIN, 11000, gy(9), layer=0)  # coin 3 near the ceiling

# ship 2 decor
_x = 9750
while _x < 13100:
    bg_pillar(_x, random.randint(10, 14), col=random.choice([1, 1004]))
    _x += random.randint(140, 220)
for dx in range(9800, 13100, 300):
    o(CHAIN_TALL, dx, gy(8), layer=5, zorder=-4)
    if random.random() < 0.8:
        o(random.choice([GEAR_L, GEAR_M, GEAR_S]), dx + 150,
          gy(random.randint(2, 8)), layer=5, zorder=-4)
    o(FIRE_L, dx + 75, 30, layer=5, zorder=-3)
    rocks_cluster(dx + 220, gy(random.randint(11, 13)), 2)
silhouette(10400, gy(5), 4.0)
silhouette(11800, gy(6), 5.0)
silhouette(12900, gy(4), 3.6)
silhouette(11200, gy(6), 6.0, col=1003)
silhouette(12600, gy(7), 5.5, col=1003)

# ================================================================ SECTION E
# Cube finale @2x : x 13200 - 15300
for _py in range(45, 286, 60):  # stacked so the exit can't be flown past
    o(PORTAL_CUBE, 13200, _py, layer=0)
o(SPIKE, 13650, gy(0), layer=0)
o(SPIKE, 14250, gy(0), layer=0)
o(SPIKE, 14800, gy(0), layer=0)
o(SPIKE, 14830, gy(0), layer=0)
platform(15100, 15190, 1)
o(SPIKE, 14450, gy(0), layer=0)
o(FAKE_SPIKE, 14480, gy(0), layer=3, zorder=-2)

_x = 13350
while _x < 15300:
    bg_pillar(_x, random.randint(5, 10), col=random.choice([1, 1, 1004]))
    _x += random.randint(90, 150)
_x = 13600
while _x < 15100:
    hang_pillar(_x + random.randint(-30, 30), random.randint(2, 5))
    _x += random.randint(280, 400)
silhouette(14100, gy(6), 4.4)
silhouette(14750, gy(7), 6.0, col=1003)
rocks_cluster(13800, gy(10), 4)
rocks_cluster(14700, gy(11), 3)
for dx in range(13400, 15200, 260):
    o(random.choice(DECO_SPIKES), dx + random.randint(-30, 30), gy(0),
      layer=3, zorder=-2)
    o(FIRE_S1, dx + 130, gy(0), layer=5, zorder=-3)
o(WHEEL_L, 14600, gy(8), layer=5, zorder=-4)
glow_run(13300, 15300, gy(1), layer=2)

# ================================================================ TRIGGERS
def color_trig(x, r, g, b, channel, dur=1.0):
    objs.append(f"1,{TRIG_COLOR},2,{x},3,0,7,{r},8,{g},9,{b},"
                f"10,{dur},23,{channel}")


color_trig(100, 55, 3, 8, 1000)       # BG deep crimson (safety set)
color_trig(3300, 25, 0, 5, 1000)      # BG darker for ship 1
color_trig(3300, 60, 2, 8, 1001)      # ground deepens
color_trig(6300, 80, 4, 12, 1000)     # BG blood red for cube 2
color_trig(9600, 140, 6, 6, 1000)     # BG brightening into ship 2
color_trig(9600, 150, 10, 12, 1001)
color_trig(13200, 60, 2, 4, 1000)     # BG dark finale
color_trig(15100, 200, 20, 20, 1002)  # line flares at the end

# ================================================================ OUTPUT
LEVEL_NAME = "Crimson Depths"
DESC = "Red-themed 3D decoration everywhere. Cube/Ship - by Vibe"
inner_objects = ";".join(objs) + ";"

color_string = ",".join([
    "1_55_2_3_3_8_11_255_12_255_13_255_4_-1_6_1000_7_1_15_0_18_0_8_1",
    "1_120_2_8_3_15_11_255_12_255_13_255_4_-1_6_1001_7_1_15_0_18_0_8_1",
    "1_70_2_4_3_10_11_255_12_255_13_255_4_-1_6_1009_7_1_15_0_18_0_8_1",
    "1_255_2_64_3_64_11_255_12_255_13_255_4_-1_6_1002_5_1_7_1_15_1_18_0_8_1",
    "1_40_2_0_3_6_11_255_12_255_13_255_4_-1_6_1003_7_1_15_0_18_0_8_1",
    "1_170_2_16_3_26_11_255_12_255_13_255_4_-1_6_1004_7_1_15_0_18_0_8_1",
    "1_255_2_40_3_60_11_255_12_255_13_255_4_-1_6_1_5_1_7_1_15_0_18_0_8_1",
    "1_255_2_200_3_200_11_255_12_255_13_255_4_-1_6_2_5_1_7_1_15_0_18_0_8_1",
])

inner = ("kS38," + color_string + ","
         "kA13,0,kA15,0,kA16,0,kA14,,kA6,0,kA7,0,kA25,0,kA17,0,kA18,0,"
         "kS39,0,kA2,0,kA3,0,kA8,0,kA4,0,kA9,0,kA10,0,kA22,0,kA23,0,"
         "kA24,0,kA27,1,kA40,1,kA48,1,kA41,1,kA42,1,kA28,0,kA29,0,"
         "kA31,1,kA32,1,kA36,0,kA43,0,kA44,0,kA45,1,kA46,0,kA47,0,"
         "kA33,1,kA34,1,kA35,0,kA37,1,kA38,1,kA39,1,kA19,0,kA26,0,"
         "kA20,0,kA21,0,kA11,0;" + inner_objects)

desc_b64 = base64.b64encode(DESC.encode()).decode()

gmd = (
    '<?xml version="1.0"?>\n'
    '<plist version="1.0" gjver="2.2">\n'
    '<dict>\n'
    '\t<k>kCEK</k><i>4</i>\n'
    f'\t<k>k2</k><s>{LEVEL_NAME}</s>\n'
    f'\t<k>k3</k><s>{desc_b64}</s>\n'
    f'\t<k>k4</k><s>{inner}</s>\n'
    '\t<k>k5</k><s>Vibe</s>\n'
    '\t<k>k8</k><i>27</i>\n'
    '\t<k>k21</k><i>2</i>\n'
    '\t<k>k41</k><i>0</i>\n'
    '\t<k>k45</k><i>0</i>\n'
    '</dict>\n'
    '</plist>\n'
)

with open(f"{OUT_DIR}/Crimson_Depths.gmd", "w") as f:
    f.write(gmd)
with open(f"{OUT_DIR}/Crimson_Depths_levelstring.txt", "w") as f:
    f.write(inner)

parts = [p.split(',') for p in inner_objects.split(';') if p.startswith('1,')]
xs = [int(p[3]) for p in parts]
ys = [int(p[5]) for p in parts]
ids = [int(p[1]) for p in parts]

valid_ids = set()
with open("objects.csv") as f:
    for line in f:
        valid_ids.add(int(line.split(',')[0]))

bad = sorted(set(i for i in ids if i not in valid_ids))
print(f"objects: {len(objs)}")
print(f"inner string: {len(inner)} chars")
print(f"x range: {min(xs)}..{max(xs)}  y range: {min(ys)}..{max(ys)}")
print(f"invalid ids: {bad if bad else 'none'}")
print(f"length approx @1x: {max(xs) / 311.58:.0f}s")
