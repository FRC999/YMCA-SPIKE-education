# Week 6 classroom crane

Use these directions with the assembled SparkBot that has a two-gear winch and a downward-facing color sensor. The [SPIKE App 3 project](../../04_Python/W06_crane.py) and [touchdown build card](../../02_Student/Printouts/W06_crane_Build_Card.md) go together. Use the Week 6 deck's function and gear-ratio slides to introduce the idea, then work through this crane's calculation below. Use the two station turns and combined run described here with this robot fitted.

## What to photograph before taking it apart

Use a ruler in the same plane as the piece, with the zero mark at one end. The inch ruler is fine. Write dimensions if they are easier to read than a photo. When listing holes, count from the nearest named end of each beam and show that end in the frame.

| Photo or measurement | What to capture |
| --- | --- |
| **1. Under the 13M crossbeam, center of the winch** | Photograph it intact from the side. If you can lift the bottom pieces off without pulling everything apart, lay the white pieces, blue collar and any spacer beside the yellow axle in the order they fit, with the face toward the crossbeam pointing the same way. A close-up of both faces of one white piece will help identify it. |
| **2. Three winch axles and the pulley axle** | Lay the vertical yellow winch axle and both offset gray axles flat against the ruler. Measure each tip to tip. Measure the yellow axle across the unpowered pulley separately, or confirm its LEGO length. Before removing the vertical stack, photograph where both ends of the gray axles sit against the gears. |
| **3. Black pegs and biscuit holes** | Separate one side's two magenta biscuits and show their facing surfaces with the two black pegs still in one biscuit. Show the peg into the longitudinal black rail and the rail hole it uses. Put a loose peg of each used length beside the ruler or give its LEGO part name. One side is enough if the other is a mirror. |
| **4. Boom supports and sensor supports** | Take a side-on view at the pulley end showing how the black double-angular arm, yellow 90° connector and magenta rail meet. Pull one such joint apart just far enough to show the hidden pin or axle and which way it points. Do the same for the base end of one sensor arm if its attachment to the chassis differs. Include both ends of the rail in one wider picture so its occupied holes can be counted. |
| **5. Both ends of the sewing thread and the platform** | On the winch, photograph how the sewing thread attaches to the bush and the first wrap. A pen sketch is enough if the tie is already hidden. Record total thread length and winding direction viewed from the black top beam. Show the load-end knot or hook. If a platform already exists, photograph its top, underside and suspension attachment points with a ruler, then show it in the air and at touchdown. |
| **6. Hub ports and sensor height** | Trace each cable and write `left wheel ___, right wheel ___, winch ___, color sensor ___` using left and right as seen looking in the travel direction. With the robot on the lane, photograph or measure the gap from the sensor face to the paper. A port list is easier to verify than overlapping cables in a photo. |

The guide already has the light-blue beam's lower anchor order, the confirmed peg counts, the tan sensor mount connectors, the upper post stack and the location of the three gray cross-axle bushes. The tooth count of the upper gray wheel can be confirmed when it is loose. The lower black gear is the driven gear used in the calculation.

## Calculate motor degrees

The 12T motor gear meshes with the black 36T gear. `36 / 12 = 3`, so one full winch-shaft turn takes three motor turns. Ideally this triples torque at the winch before friction. The gray wheel turns on the same shaft and adds no gear stage. The white narrow rim is an unpowered direction-changing pulley. With the single thread fall shown in the guide, one millimeter of thread taken up raises a taut platform by about one millimeter.

```text
thread travel per drum turn ≈ π × effective winding diameter
drum turns = desired rise in mm / thread travel per drum turn
motor degrees = round(drum turns * 3 * 360)
```

The 3713-family bush used in the kit has an approximately 5.6 mm center barrel in the LDraw model. Its flanges are 7.2 mm across. Use the barrel and thin sewing thread near the first winding layer to estimate `π × 5.6 ≈ 17.6 mm` per drum turn. The nominal predictions are **491 motor degrees for 8 mm** and **246 degrees for 4 mm**. Have students predict the second number before calling `lift_degrees(4, NOMINAL_MM_PER_TURN)`. The function returns the motor angle. [SPIKE Prime inventory](https://brickset.com/inventories/45678-1) · [LDraw bush](https://library.ldraw.org/library/official/parts/3713.dat) · [Barrel primitive](https://library.ldraw.org/library/official/p/bush0.dat) · [LDraw scale](https://www.ldraw.org/article/218.html)

To tune the prediction, start from a repeatable low position with the thread taut and an unloaded platform. Run a short, supervised movement through clear travel and measure the rise against a fixed ruler. For example, if 360 motor degrees lift 6 mm, the kit winds `6 * 1080 / 360 = 18 mm` per drum turn. Repeat from the same mark and starting wraps. Layers of sewing thread add to the winding diameter. Enter the measured result in `THREAD_MM_PER_TURN` to override the nominal value.

## Set up the lane and code

1. Reuse the [Week 5 light lane and movable dark strip](../../02_Student/Printouts/W05_Delivery_Strip_Full_Size_Field.pdf). Start with the sensor on light paper and the whole runway clear. Set the low mark so the platform hangs level with its lowest piece just clear of the start surface. For an empty route trial, put the strip far enough away for the tray to clear the ground before the robot reaches it. At the rehearsed stop, mark where the suspended tray will land. Position the bay on the cube's exit side of that point. The sensor and pulley are at opposite ends of the robot.
2. Trace the ports and set them in the project. Use `jog` at a clear position with an empty platform to confirm `UP_SIGN`. Set `FORWARD_SIGN` toward the marker. Read reflection over the light lane and dark strip at the actual sensor height, then set `MARKER_THRESHOLD` between the readings. Set `DRIVE_STEP_LIMIT` for a measured distance inside the clear runout. One 12-degree wheel step is about 6 mm for a 56 mm wheel. Test `route` with the strip present and with it removed.
3. Use the fixed low mark with taut thread. Confirm a safe raise limit and an 8 mm test rise in `lift` mode. With the prototype in place and wheels stationary, measure how far the winch needs to unwind from the raised position to touch down and tip. `MAX_LOWER_DEGREES` is the tested limit for the **total** unwind angle. `EXTRA_PAYOUT_DEGREES` is the small additional angle beyond reversing the lift, if touchdown requires it. Keep just enough slack for the platform to tip.
4. Rehearse `deliver` with an empty platform before adding a foam cube. The robot starts moving and lifting together. It brakes on the strip, confirms the dark reading while stationary, then lowers after the raise finishes. A missed strip or reported motor failure produces no automatic lowering. After a miss, support the tray and reset at the low mark with a mentor. After unloading, reset the tray and wind out excess slack before running again.

| Kit | Left, right, winch, color | Up sign / drive sign | Thread mm per turn | Light / dark / threshold | Steps | Max raise / max lower / extra payout |
| --- | --- | --- | --- | --- | --- | --- |
| A | | | | | | |
| B | | | | | | |

## Run two 15-minute station turns

**Build station.** Give each team a small prebuilt platform with a removable suspension point, spare beams or bricks, hinge parts and one foam cube. Ask for two sketches before showing examples. Ask what keeps the cube on in the air, what part touches first, how the cube leaves and how they reset. Have teams choose one idea, lower it by hand to the course surface twice and improve one thing. Use the second idea for a comparison if they finish early.

**Mentor hints if teams get stuck.** Attach a short wedge or foot under the end opposite the exit. The foot hits first, the far edge comes down as the thread relaxes, and the deck slopes toward the bay. For a second approach, try a hinged tray with a floor-contact lever that tips it. A third approach uses a flap or gate whose foot releases it at touchdown. Try hand-lowering each design. A platform with a wedge can still hang tilted or land without enough slope, so ask which suspension point and foot height keep the cube aboard until touchdown.

**Programming station.** Predict with the 3:1 ratio and the nominal barrel diameter. Run `predict` at two heights and compare against predictions using the measured winding rate for that kit. If rehearsed, run `lift` once and measure the rise. Route calibration uses the Week 5 dark-marker idea and is independent of the platform design.

**After the swap.** Use the usual combined-run slots at minutes 44–47 and 47–50. Fit the approved release, run `deliver`, and measure the rise. A successful run keeps the cube aboard in motion, stops on the strip and deposits the cube in the bay at touchdown. If a mechanism is too slow to reset or needs a second attempt, the team can show its hand test and explain what it would change.
