# Week 6 classroom crane

Use the assembled SparkBot with the [Week 6 print packet](../../02_Student/Printouts/W06_Class_Print_Packet.pdf) and [slides](../../03_Presentations/W06_lift.pptx). Demonstrate and rehearse with the [complete mentor program](../../04_Python/W06_crane.py). Give students a separate copy of the [starter program](../../04_Python/W06_crane_starter.py) for the extension. Each file can be pasted into its own SPIKE App 3 Python project. The packet includes the [touchdown build card](../../02_Student/Printouts/W06_crane_Build_Card.md).

## Confirmed setup

Port A is the left wheel, B is the right wheel, E is the large winch motor and F is the downward color sensor. On the tested crane, motor direction −1 winds in/up and +1 pays out/down. The lift ran stably at 800 motor degrees per second. The class project sets drive speed to 120 wheel degrees per second. Rehearse the complete run on the marked lane before using `deliver` in class.

At the pulley end of each magenta rail, the tan peg/cross-axle connector in the end hole joins the rail to the yellow 90° angle element. A second tan connector in the next hole inward joins the rail to the black double-angular boom arm. The rail also uses a tan connector at the yellow support at the gear end. Use the photos to match the mirrored orientation.

## What to photograph before taking it apart

Use a ruler in the same plane as the piece, with the zero mark at one end. The inch ruler is fine. Write dimensions if they are easier to read than a photo. When listing holes, count from the nearest named end of each beam and show that end in the frame.

| Photo or measurement | What to capture |
| --- | --- |
| **1. Under the 13M crossbeam, center of the winch** | Photograph it intact from the side. If you can lift the bottom pieces off without pulling everything apart, lay the white pieces, blue collar and any spacer beside the yellow axle in the order they fit, with the face toward the crossbeam pointing the same way. A close-up of both faces of one white piece will help identify it. |
| **2. Three winch axles and the pulley axle** | Lay the vertical yellow winch axle and both offset gray axles flat against the ruler. Measure each tip to tip. Measure the yellow axle across the unpowered pulley separately, or confirm its LEGO length. Before removing the vertical stack, photograph where both ends of the gray axles sit against the gears. |
| **3. Black pegs and biscuit holes** | Separate one side's two magenta biscuits and show their facing surfaces with the two black pegs still in one biscuit. Show the peg into the longitudinal black rail and the rail hole it uses. Put a loose peg of each used length beside the ruler or give its LEGO part name. One side is enough if the other is a mirror. |
| **4. Remaining support joints** | Show how one yellow 90° connector attaches to the structure beneath the magenta rail. Show the top attachment of one black sensor arm at the upper black crossbeam if the joint is easy to expose. The tan rail connectors and tan connectors into the color sensor have been identified. |
| **5. Both ends of the sewing thread and the platform** | On the winch, photograph how the sewing thread attaches to the bush and the first wrap. A pen sketch is enough if the tie is already hidden. Record total thread length and winding direction viewed from the black top beam. Show the load-end knot or hook. If a platform already exists, photograph its top, underside and suspension attachment points with a ruler, then show it in the air and at touchdown. |
| **6. Sensor height** | With the robot on the lane, photograph or measure the gap from the downward sensor face to the paper. The four port assignments are confirmed above. |

The guide already has the light-blue beam's lower anchor order, the confirmed peg counts, the tan sensor mount connectors, the upper post stack and the location of the three gray cross-axle bushes. The tooth count of the upper gray wheel can be confirmed when it is loose. The lower black gear is the driven gear used in the calculation.

## Calculate motor degrees

The 12T motor gear meshes with the black 36T gear. `36 / 12 = 3`, so one full winch-shaft turn takes three motor turns. Ideally this triples torque at the winch before friction. The gray wheel turns on the same shaft and adds no gear stage. The white narrow rim is an unpowered direction-changing pulley. With the single thread fall shown in the guide, one millimeter of thread taken up raises a taut platform by about one millimeter.

```text
thread travel per drum turn ≈ π × effective winding diameter
drum turns = desired rise in mm / thread travel per drum turn
motor degrees = round(drum turns * 3 * 360)
```

The 3713-family bush used in the kit has an approximately 5.6 mm center barrel in the LDraw model. Its flanges are 7.2 mm across. Use the barrel and thin sewing thread near the first winding layer to estimate `π × 5.6 ≈ 17.6 mm` per drum turn. The nominal prediction is **6,139 motor degrees for 10 cm (100 mm)** and **61,388 degrees for 1 m (1,000 mm)**. Use `PREDICT_MM` to calculate a distance above 1 m as well. Keep π × 5.6 unrounded until the final answer. The function returns the motor angle. [SPIKE Prime inventory](https://brickset.com/inventories/45678-1) · [LDraw bush](https://library.ldraw.org/library/official/parts/3713.dat) · [Barrel primitive](https://library.ldraw.org/library/official/p/bush0.dat) · [LDraw scale](https://library.ldraw.org/documentation/ldraw-file-format/ldraw-file-format-specification)

To tune the prediction, start from a repeatable low position with the thread taut and an unloaded platform. Run a short, supervised movement through clear travel and measure the rise against a fixed ruler. For example, if 360 motor degrees lift 6 mm, the kit winds `6 * 1080 / 360 = 18 mm` per drum turn. Repeat from the same mark and starting wraps. Layers of sewing thread add to the winding diameter. Enter the measured result in `THREAD_MM_PER_TURN` to override the nominal value.

## Set up the lane and code

1. Use the [Week 6 lane and movable dark strip](../../02_Student/Printouts/W06_Lift_Full_Size_Field.pdf) or reuse the assembled Week 5 lane. Start with the sensor on light paper and the whole runway clear. Set the low mark so the platform hangs level with its lowest piece just clear of the start surface. Start with the near edge of the strip at 25 cm. At the rehearsed stop, mark where the suspended tray will land. Position the bay on the cube's exit side of that point. The sensor and pulley are at opposite ends of the robot.
2. Verify the saved ports and winding sign on each kit. Use `jog` at a clear position with an empty platform. Set `FORWARD_SIGN` toward the marker. Read reflection over the light lane and dark strip at the actual sensor height, then set `MARKER_THRESHOLD` between the readings. Set `DRIVE_STEP_LIMIT` for a measured distance inside the clear runout. One 12-degree wheel step is about 6 mm for a 56 mm wheel. Test `route` with the strip present and with it removed.
3. Start with a short measured rise in `lift` and a short measured drop in `lower`. Set `LIFT_MM` and `DROP_MM` separately. Measure the drop from the bottom of the platform in its carrying position to the landing surface. `EXTRA_PAYOUT_DEGREES` adds just enough slack for the release, if needed. Enter tested limits for the full raise and full payout, including any extra slack.
4. Rehearse `deliver` with an empty platform before adding a foam cube. The robot starts moving and lifting together if `LIFT_MM` is positive. It brakes on the strip, confirms the dark reading while stationary and lowers after the raise finishes. A missed strip or reported motor failure produces no automatic lowering. Support the tray and reset with a mentor before each repeat.

| Kit | Left, right, winch, color | Up sign / drive sign | Thread mm per turn | Light / dark / threshold | Steps | Max raise / max lower / extra payout |
| --- | --- | --- | --- | --- | --- | --- |
| A | | | | | | |
| B | | | | | | |

## Run two 15-minute station turns

**Build station.** Give each team a small prebuilt platform with a removable suspension point, spare beams or bricks, hinge parts and one foam cube. Ask for two sketches before showing examples. Ask what keeps the cube on in the air, what part touches first, how the cube leaves and how they reset. Have teams choose one idea, lower it by hand to the course surface twice and improve one thing. Use the second idea for a comparison if they finish early.

**Mentor hints if teams get stuck.** Attach a short wedge or foot under the end opposite the exit. The foot hits first, the far edge comes down as the thread relaxes, and the deck slopes toward the bay. For a second approach, try a hinged tray with a floor-contact lever that tips it. A third approach uses a flap or gate whose foot releases it at touchdown. Try hand-lowering each design. A platform with a wedge can still hang tilted or land without enough slope, so ask which suspension point and foot height keep the cube aboard until touchdown.

**Programming station.** Copy the tested kit settings to each team's starter. Run `predict` at 100 and 1,000 mm, then predict the measured drop. With `LIFT_MM = 0`, put the platform at carrying height and enter the approved `DROP_MM` and `MARKER_THRESHOLD`. Try `route` with the strip present and removed while the winch stays idle. In `student_delivery`, have students await `seek_marker`, save its result, and write an `if` that calls `lower_after_raise` only for a confirmed stop.

**After the swap.** Use the combined-run slots at minutes 44–47 and 47–50. Review each team's recipe and use its completed starter for both empty `deliver` tests. On a hit, the wheels stop at the strip before the platform lowers. On a miss, the wheels stop at the travel limit and the platform stays up. After both pass, restore the strip and try the approved release with the foam cube. If time runs short, keep the empty tests and ask the team to show its release by hand.

## Extension · Stop on a black line and lower to the floor

1. Use the team's recipe after it passes both short `deliver` tests. The mentor reference checks that the `seek_marker` result is `"marker"` before it awaits `lower_after_raise`.
2. Set up a clear landing area for one light foam cube. For a table-to-floor run, keep the robot wheels on the tabletop. Position a fixed wheel stop beyond the black line and before the table edge. Secure the lane and rehearse a marker miss with the tray supported. Set `LIFT_MM = 0` if the platform already starts at carrying height. Enter the measured platform-to-floor gap in `DROP_MM`.
3. Check the usable thread length, wrap capacity, anchoring and measured winding rate over the intended stroke. A long stroke can change the effective rate as layers build up or unwind. Rehearse the whole stroke empty, then with the foam cube. The program sends a long movement in smaller commands and stops at a motor fault. Use a measured raise and payout limit for this setup before attempting a meter or more.
