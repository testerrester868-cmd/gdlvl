# Crimson Depths

A **red-themed Geometry Dash 2.2 level** with 3D decoration covering every section.
Generated programmatically — 2,384 objects, ~45 seconds, Harder difficulty.

## Files

| File | What it is |
|---|---|
| `Crimson_Depths.gmd` | The level, ready to import into Geometry Dash |
| `Crimson_Depths_levelstring.txt` | Raw inner level string (for save-file editing) |
| `generate_level.py` | The generator that builds the level |
| `objects.csv` | Object ID reference used for validation |

## Level overview

| Section | Gamemode | x-range | Notes |
|---|---|---|---|
| A | Cube 1x | 0 – 3300 | spikes, platform hops, yellow pad + orb |
| B | Ship 1x | 3300 – 6300 | 8-block corridor, sawblades, tight gap |
| C | Cube 1x | 6300 – 9600 | pink pad, double-orb bridge, descending steps |
| D | Ship 2x | 9600 – 13200 | wide corridor, sawblade pairs |
| E | Cube 2x | 13200 – 15300 | spaced jumps, victory platform |

- 3 user coins hidden along the route
- 8 color triggers shift the background/ground through shades of crimson
- Official song: Power Trip (#27)

## 3D decoration everywhere

Every part of the level uses 3D-styled objects:

- **3DL outlines** (IDs 506/507/509) on the top edge of *every* floor block,
  platform, staircase, column and ceiling — the classic extruded 3D look
- **Background pillars** (212/213) stacked 4–14 blocks tall behind the whole level
- **Hanging stalactite pillars** (flipped 212/213) giving a cave feel in cube parts
- **Giant scaled silhouettes** (734) in two depth layers for parallax
- **Floating rock clusters** (1348–1362) in the sky
- **Chains** (41/498), **spinning gears** (678–680), **wheels** (137/138) and
  **fire animations** (920/923/924) lining the ship corridors
- **Glow lines** (503) running along the floor and corridor walls
- Decorative + fake spikes mixed with real hazards for depth

## How to import the level

The `.gmd` format isn't imported by the stock game; use one of these:

**Option A — GDShare (easiest)**
1. Download [GDShare](https://github.com/HJfod/GDShare/releases)
2. Open GDShare → *Import* → select `Crimson_Depths.gmd`
3. Launch GD — the level appears in **Creator → My Levels**

**Option B — GD Level Importer mod**
1. Install a `.gmd` importer (e.g. a GDShare-style importer or Geode level importer)
2. Drag `Crimson_Depths.gmd` onto the importer while GD is closed
3. Launch GD — the level is in My Levels

**Option C — save-file editing (advanced)**
1. Back up your GD save (`CCLocalLevels.dat` / `CCGameManager.dat`)
2. Open the save with a save editor (e.g. GDShare's save tool)
3. Paste the contents of `Crimson_Depths_levelstring.txt` as a new level's `k4` value

## Regenerating

```bash
python3 generate_level.py
```

Tweak the constants at the top of the script (hazard IDs, section lengths,
decor density) and rerun to produce a new variant.
