# Week 8 Color Discovery Race

Two teams of six get an assembled basic SparkBot, two loose wheel motor leads, a loose color sensor and a starter. The goal is to attach the sensor, configure the hardware in Python, collect all four distinct colors and stop on black.

[Student starter](../../04_Python/W08_color_race_starter.py) · [Mentor program](../../04_Python/W08_color_race.py) · [Class packet](../../02_Student/Printouts/W08_Class_Print_Packet.pdf)

## Mechanical and electrical setup

Use each kit's existing rigid chassis. Remove the gyro sight if it interferes. Prepare per team: one SPIKE color sensor (45605), one 5L beam (32316), one 7L beam (32524), two 3×5 bent liftarms (32526), two tan peg/cross-axle connectors (3749), six 2L friction pins (2780), two 3L friction pins (6558) and a metric ruler. These are a build pack for adapting to the two actual bases. Use spare beams as required by the chosen mount.

1. Find two fixed chassis holes that the team can reach. Attach a crossbeam or bracket with two pins. Use one or both bent beams to hold the color sensor downward in front of the wheels, with its optical face parallel to the mat. Start with the face about 10–20 mm from the paper. Use the tan peg/cross-axle connector if it matches the sensor's mounting recess, as in Week 6. Brace any mount that twists. Keep the sensor, cable and beams clear of the tire path. Check spacing and the attachment holes on the real bases.
2. Route each lead to the hub with slack, keeping cables out of the wheels. Identify the left and right drive motors from the perspective of looking forward from the rear of the robot. Choose three different ports A–F, plug the leads in, and record which component uses each. Match those physical choices in the code. Leave access to Stop and the hub display.
3. The build pair fits the sensor, the wiring pair traces cables, and the programming pair leads the starter edits. All six review the port map and integration. Hold or support the robot with both wheels free of the floor when running the individual wheel jog test.

## What students code

1. Write the three port assignments at the top. The starter supplies None and the mentor reference uses A, B and F as an example. Enter the actual selected ports using port.A through port.F.
2. In make_collection(), create and return an empty set with set(). Each run starts fresh. A dictionary maps a color ID to its printed name. A set keeps unique IDs, and the order of discovery does not change its count. Writing {} creates an empty dictionary.
3. In observe_color(visited, detected), return True for black so the supplied drive loop stops. For the four allowed colors, add the detected ID to visited. Return False for white, other colors and allowed checkpoint colors so the robot continues.
4. Use logic mode to test on sample color IDs without moving a robot. It checks duplicate red, white gaps, four unique colors and the black stop decision. Read the report function to see how len(visited) counts colors and the dictionary converts their IDs to names.
5. During integration, use check to read actual devices and test colors, jog to identify the wheels with both wheels supported, measure to calibrate travel, and race once all checks pass. Use the mentor code to trace a problem if needed.

## Calibration and speed

1. Select check, hold the actual colored papers under the downward sensor and confirm the Console reports white, red, blue, green, yellow and black correctly. If a color is missed or misidentified, square the sensor, vary its height by a small amount and test again. Replace poorly recognized print patches with tested matte paper cut to the same width. Keep black border markings out of the sensor path.
2. Select jog and support both wheels above the floor. Confirm the printed left and right names correspond to the moving wheel. Correct the wiring or assignments. On clear floor with space in both directions, select measure to turn the paired wheels 360°. If the robot drives backward, change FORWARD_SIGN from +1 to -1 and repeat.
3. Measure displacement for 360 wheel degrees in cm. Compute an initial cutoff as int(130 × 360 / measured_cm). Example: 18 cm gives 2600 degrees. Enter it into MAX_TRAVEL_DEGREES. The field starts at 15 cm, black is 120–130 cm, and ends at 160 cm. Verify a missing-black rehearsal stops within the runout (before the field end) at the highest approved speed. Use each kit's verified limit. Never use a zero or untested cutoff for a powered race.
4. Start race at SPEED=200, SAMPLE_MS=20. Test first on each field. Adjust speed in the program's 120–500 wheel-degree/s range or delay in its 10–100 ms range. Change one value at a time. Set a speed cap appropriate for the verified runout and sensor mount. Keep the calibrated cutoff and 30-second backup limit. A brake command follows the stop decision or a limit/fault. Do not print each sample in the loop.

## Run and score

Field A and field B are both 24 × 160 cm. They have the same four unique colors, six stripes, start and black finish locations, with different sequences and stripe positions. The lines are 5 or 6 cm wide; black is 10 cm. The first and last pages are clear lead-in and runout. Assemble each set in number order at Actual Size. The team must start the sensor over the marked white START location.

Use the same stopwatch judge or synchronized timers for both rounds. Start timing on first wheel movement, stop timing when the robot has fully stopped. Qualify a run only when it stays in the lane, crosses the colored course autonomously, reports exactly red, blue, green and yellow (4), and stops with the sensor over the black finish strip. Verify this visually while the robot is stopped. Program time is a reference. Record partial discoveries and exact failure reason for discussion.

Round 1: team 1 on field A, team 2 on field B. Round 2: exchange fields, keeping each team's robot, mount, code and settings fixed. The winner is the team with two qualified runs and the lowest sum of stopwatch times. If only one team has two qualified runs, that team wins. If neither has two qualified runs, rank by number of qualified runs and discuss the observed results. Equal qualified totals with incomplete runs or equal valid times are a tie. Spare time can be used for one practice retry without changing official results. Avoid credit for manually moving the robot during a run.

At 55–60, have all six teammates explain a contribution. Each team saves the working project and its two sets of readings. Record class results privately.

[SPIKE App 3 Python reference](https://tuftsceeo.github.io/SPIKEPythonDocs/SPIKE3.html)
