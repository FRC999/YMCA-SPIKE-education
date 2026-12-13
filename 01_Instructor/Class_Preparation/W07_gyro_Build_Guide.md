# Week 7 sight build and gyro calibration

Use the basic SparkBot. Port A is the left wheel motor and B is the right wheel motor. The zeroed heading comes from the hub. Remove the Week 6 crane attachment and keep the hub firmly fixed, accessible and level. Prepare one matching practice mount for each build table.

[Illustrated guide](../../02_Student/Printouts/W07_gyro_Build_Guide.pdf) · [Mentor program](../../04_Python/W07_gyro.py) · [Student starter](../../04_Python/W07_gyro_starter.py)

## Prepare the mounts

1. On each base, choose two accessible round holes in a rigid beam above the wheels. Use holes two intervals apart (16 mm center-to-center) along the fore-aft direction. If the actual base has no usable pair, fasten a short Technic rail to two existing rigid points and use two of its holes. Keep the hub buttons, ports, wheel path and caster clear. Match this docking pair on a loose 5L beam or cardboard-backed Technic proxy for each build table.
2. For each team pack, provide one thick 5L beam (32316), one thick 11L beam (32525), two 2L friction pins (2780), and two small pieces of contrasting removable tape. Pre-fit one reference sight per kit. Color is interchangeable. Choose which beam gives a longer sight line while staying within the footprint of the robot where possible.
3. With the hub stopped, use the two dock pins to attach the sight beam parallel to the chassis centerline. The sight can sit to one side of that line. It must point in the same direction. Do a gentle tug and slowly hand-turn the stopped robot over the full arc to check wheel, cable and mat clearance.

## Build a removable sight

1. Put two friction pins in sight-beam holes 1 and 3 (count from the end nearest the hub). Clip both to the template's marked pair. Put one bright aiming mark near each end directly over the row of holes. Both marks define one line.
2. Align the marks with the printed fore-aft line on the proxy. Remove and reinstall the beam twice. Try the short or long beam and decide which way makes it easier for another teammate to see a small change of angle. Keep the stronger fit.
3. When your group gets the robot back, fit the sight while stopped. Sight from above along both marks. Match the sight line to a parallel direction on the angle mat. The bracket and pointer stay still relative to the robot.

## Calibrate both robots

1. Set the mat flat on a hard level surface and clear space around the full swept footprint. Center the midpoint of the drive axle on the pivot mark. Square the chassis to HOME using the sight. Keep it still during each run's zeroing.
2. On each kit, set MODE to read. After the Console says to turn, slowly turn the robot right by hand on the mat. Set YAW_RIGHT_SIGN to +1 if the raw number increases and -1 if it decreases. Confirm a left turn has the opposite sign. Use the gyro on a level, firmly mounted hub. Read supplies a short no-drive window.
3. Set WHEEL_RIGHT_SIGN to +1 and try jog from HOME. If the wheels pivot the robot left, set it to -1 and repeat. Return to HOME. Set a conservative initial WHEEL_QUARTER_TURN of 120 and try wheel. Increase in small steps or scale it by 90 divided by the observed physical turn angle, staying within the program's range of 30-420. Save the value that aims close to +90. The wheel-only mode reports yaw after stopping and uses only the fixed wheel command to decide when to stop.
4. Run gyro from HOME. Verify it aims at +90. Then run the mentor route and verify +45, +90 and 0. Count an aim within 5° on the mat as a classroom pass. Check that the measured gyro approaches each target and the wheels stop. Recheck signs, alignment, hub rigidity or grip if anything disagrees. Rehearse both modes on the actual surface using each kit's own settings. Keep the original reference sight if a team part is loose.
5. Copy the tested sign settings and wheel command into the student starter for each kit. Set MODE to route for the student code. If one robot falls short in rehearsal, share the passing kit. Hand-trace station keys and compare sight designs while waiting.

## Read the angle mat

Aim for the printed marks and record the nearest 5° tick after the robot stops. View the sight from directly above. A straightedge laid alongside the two marks on the stopped bot helps read the angle, especially if the sight is off center. Match the direction of the sight to the angle ray rather than using the position of a single tip. The extra ticks past ±90° let you record a turn that goes too far. The route pauses two seconds at each station after students add show_heading. Repeat a trial if the midpoint of the wheel axle shifts more than about 10 mm from the pivot mark.

For comparison use the same kit, floor, sight, HOME start and +90° target for both methods. Record the absolute error, the difference between the target and the angle read from the mat. Do two attempts per method if time allows. During the named route, zero once at the beginning and leave the robot in place between turns. The gyro report is a second observation. Keep the printed mat as the independent reference.

| Kit | Raw right sign | Powered jog sign | Wheel command | Wheel aim on mat | Gyro aim on mat | Route rehearsed |
| --- | --- | --- | --- | --- | --- | --- |
| A | | | | | | |
| B | | | | | | |

[LEGO Large Hub specifications](https://education.lego.com/en-us/products/lego-technic-large-hub-for-spike-prime-/45601/) · [SPIKE App 3 motion sensor reference](https://tuftsceeo.github.io/SPIKEPythonDocs/SPIKE3.html#motion_sensor)
