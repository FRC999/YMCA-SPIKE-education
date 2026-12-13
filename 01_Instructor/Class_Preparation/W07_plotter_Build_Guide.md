# Week 7 robot plotter build and calibration

Use the SparkBot drive base. Before conversion, photograph the Week 6 crane. Remove the boom, gears and cord. Keep the chassis wired **A left, B right, E large tool motor**. Disconnect F. Retain access to the hub Stop button.

[Illustrated build and calibration PDF](../../02_Student/Printouts/W07_plotter_Build_Guide.pdf) · [Mentor program](../../04_Python/W07_plotter.py) · [Student starter](../../04_Python/W07_plotter_starter.py)

## Gather the parts

| Quantity | Part |
| --- | --- |
| 1 per kit | SPIKE Prime Large Angular Motor 54675c01 |
| 1 per kit | Straight thick 11L liftarm 32525 |
| 2 per kit | Straight thick 5L liftarm 32316, one spacer and one rocker |
| 2 per kit | 3L friction pin 6558 |
| 1 per kit | 1×2 liftarm with an axle hole and a pin hole 60483 |
| 1 per kit | 5L cross axle 32073 |
| 2 per kit | Full axle bush 3713 |
| 1 per kit | 2L friction pin 2780, for the rocker key |
| 2 per kit | Reusable narrow cable tie, about 3 × 150 mm, plus a small foam pad |
| 1 per team and 1 reference per kit | Thick L-shaped 2×4 liftarm 32140 |
| 2 per holder | 2L friction pin 2780 |
| 2 per holder | Rubber bands about 20–25 mm laid flat |
| 1 per holder | Craft foam strip, about 6 × 22 × 1 mm |
| 1 each per team, plus spares | Washable fine bullet-tip marker, 8–10 mm round barrel, and standard HB/#2 wood pencil, about 7–8 mm |
| 1 per team | Card shim stock, about 20 × 25 mm |
| 1 per build station | Loose 5L liftarm as a docking proxy |
| 1 set per kit | Four mat tiles, smooth sacrificial backing, fresh US Letter paper, low-tack tape, metric ruler |

Use the same marker model on both kits. Prepare a moderate pencil point. A light but readable pencil line is enough for the optional comparison.

## Mentor preassembly

1. Use the outside face of a black longitudinal chassis rail at the cleared boom end. Count from the rail end toward the hub. Align the five holes of the spacer with the last five exposed chassis holes. Set holes 1–5 of the 11L backbone over the spacer, leaving holes 6–11 overhanging the cleared end. Insert a 3L friction pin at holes 1 and 5 through all three layers. Use the mirror side if needed. Verify that each chassis actually has the five-hole exposed run and space beside it before fitting this mount.
2. Tie the motor case lengthwise against the backbone with a foam pad between them. Place the white output end beyond the cleared chassis end, with the shaft pointing sideways and horizontal. Wrap and close two narrow reusable ties around the fixed case and backbone near holes 6 and 9. Keep ties clear of shaft, wiring and rocker. The case must stay square when tugged and clear the wheel, floor and hub. Use a different fit only if a mentor can document and rehearse it.
3. Number the 5L rocker holes R1 to R5 from shaft to tip. Pin the round hole of the 60483 key to R2 with a black 2L pin. The key's cross hole aligns with R1. Viewed from outside, the axle passes through outer bush, R1, key cross hole, inner bush, then into the motor's cross output. Press the bush stack together while preserving clearance. Pull lightly to verify axle engagement. The key transfers rotation to the round-hole rocker. Clock the rocker so it is nearly horizontal pointing out over clear paper in its DOWN position.
4. Preassemble both drives. Sort four holder bags and provide a 5L docking proxy at each build table. Builders do not need either powered robot to make their holder.

## Student holder

1. Point the 32140 L liftarm's long leg up and its short extension toward the motor. Count its upright holes from the elbow as V1 through V4. Fit one black pin at V1 and one in the short extension. Clip the two pins into R5 and R4 respectively, on the outer face.
2. Lay the foam pad on the outside of the upright and secure the marker tip-down with one band near V2 and one near V4. The tip should point nearly straight down at DOWN. Grip the shaft against a gentle twist and slide. Leave room for a mentor to adjust its depth after fitting.
3. Fold the card into a shallow V to cradle the thinner hex pencil against the foam. Try different fold depths and check which stops twisting without overtightening the bands. Keep marker as the baseline. Compare pencil on scrap if the mentor has time to verify the tool fit. Mark separate insertion depths for the two tools.

## Calibrate each kit

1. Tape the four mat tiles flat and tape a fresh Letter sheet inside the printed outline. Copy the PEN START dot to the center of the overlay, 25 mm from its near edge, level with the printed TIP ticks. Square the chassis to the arrow. Keep the backing, paper, tires, and slow code speed consistent.
2. With motor stopped, set the rocker by hand so the marker clears the sheet by 3–5 mm. In the mentor program, run `MODE = "read"` and enter the printed absolute angle as `PEN_UP`. Put witness marks on the arm and case at UP. Move the arm gently until the tip just touches paper and use `read` again for `PEN_DOWN`. Use a 6–22° short arc, starting around 8–12°. Angles can straddle zero. Refit the shaft or slide the marker if you cannot get clearance and light contact. Never drive the arm into a stop.
3. Return the arm to UP by hand before starting. Run `MODE = "pen"` on scrap. The tool should clear a 3 mm gauge at UP and touch lightly at DOWN. With the arm stationary, slide scrap under it to check the mark. Back off if paper wrinkles or a wheel lifts. For pencil, keep the angles and adjust the tool depth and shim. Record both barrel-depth marks.
4. Remove the clip-on holder. Mark the chassis beside the ruler. Use `MODE = "measure"` for three raw 360-wheel-degree moves. Measure displacement each time from the same start. Flip `FORWARD_SIGN` if it drives against the arrow and repeat. Enter the mean distance in mm as `DRIVE_MM_PER_360`. Investigate grip and alignment if the range or sideways drift exceeds 5 mm.
5. Refit the marker. Set `MODE = "plot"`, align UP and select `"sample"`. Two consecutive runs pass with continuous **44 mm ink, 22 mm clear gap, 44 mm ink**, each within 5 mm. Recheck wheel scale if all lengths are off together. If a gap has ink, check clearance and then trace the dictionary entry for `gap`. If an arm jams or a move stops early, stop and fix the problem before returning the arm to UP for another run.
6. Copy the kit settings to its student starter. Recheck UP and DOWN after fitting each team's holder. Save kit, holder, marker model, depth, calibration and a sample drawing for Week 8. If one kit fails, alternate on the passing kit and hand-trace at the other station.

| Kit | UP angle and clearance | DOWN angle | Forward sign | Three wheel readings and mean | Tool depth marks | Two plots pass? |
| --- | --- | --- | --- | --- | --- | --- |
| A | | | | | | |
| B | | | | | | |

The chassis interface and full sweep require hands-on confirmation on both kits. [LEGO motor specifications](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltb9abb42596a7f1b3/5f8801b5f4c5ce0e93db1587/le_spike-prime_tech-fact-sheet_45602_1hy19.pdf?locale=en-us) · [SPIKE Prime parts inventory](https://v2.bricklink.com/en-us/catalog/set/45678-1/inventory) · [SPIKE App 3 motor API](https://tuftsceeo.github.io/SPIKEPythonDocs/SPIKE3.html)
