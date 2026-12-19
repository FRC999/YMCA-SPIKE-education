# Python code guide

Use SPIKE App 3 Python on a SPIKE Prime hub. Paste the entire weekly source file into one new Python project. These are not desktop-Python programs or native SPIKE project bundles. Keep a known-good copy.

Port map: A left wheel motor, B right wheel motor, C distance sensor, D color sensor. Trace cables physically. Any auxiliary attachment motor in the LEGO base remains unplugged for this program. Use the mentor smoke test before movement.

Students edit the marked recipe. In Week 6 they call a function that returns a motor angle. The supplied support layer handles the robot’s motion.

## Teaching commands

```python
await signal("Y")
await pause(500)
await drive(180)
await turn(90)
result = await park(150)
result = await seek_marker(40)
```

drive and turn use wheel degrees. turn(90) does not promise a 90-degree heading change. SPEED is wheel degrees per second. park uses millimeters. seek_marker uses reflected light on a 0–100 scale. Calibrate thresholds on the real surface.

Support code limits drive to 0–1080 wheel degrees, pivots to -360–360 wheel degrees, parking thresholds to 100–250 mm, and reflection thresholds to 1–99. Parking permits 12 short steps, marker seeking 24. Each search takes a final sensor reading after its last allowed move. Keep these bounds.

## Results to interpret

`near` means the parking threshold was reached. `marker` means the dark strip was detected. `invalid` means the distance sensor returned a negative reading and movement stopped. `limit` means the movement budget ended without a target detection. A limit is not mission success.

## Offline checks and local rehearsal

For Week 7 use the [gyro starter](W07_gyro_starter.py), [mentor reference](W07_gyro.py) and [build and calibration guide](../01_Instructor/Class_Preparation/W07_gyro_Build_Guide.md). Copy the verified settings per kit before class. See the [instructor code guide](../01_Instructor/Class_Preparation/W07_gyro_Code_Guide.md) for each setting and the calibration sequence.

The package checks Python syntax, loop counts, sensor threshold boundaries, invalid distance readings, movement limits, and stopping on a simulated sensor exception with mock modules. These checks do not emulate motors, sensor noise, battery state, firmware, mounting, geometry, or real floor behavior. Complete the hardware acceptance record in the instructor guide.

## Recipe reading cards

### Week 1: Meet your robot

```python
await signal("Y")
await pause(500)
await drive(90)
```

Number these actions in run order: drive, show Y, wait. What changes if the first and last lines trade places?

### Week 2: Delivery to a target

```python
wheel_degrees = 180
await drive(wheel_degrees)
await signal("D")
```

Measure wheel circumference C in centimeters. Predict the centimeters traveled for 180 and 360 wheel degrees using (degrees / 360) × C. For the 40 cm target, calculate (40 / C) × 360 and round at the end. Keep SPEED = 200 and the 0–1080-degree limit. Test the prediction on the real floor.

### Week 3: Robot dance studio

```python
for beat in range(3):
    await drive(90)
    await turn(90)
await signal("D")
```

How many drives? How many turns? Does the final D repeat? Which indentation tells you?

#### Week 3 build and dance test

Attach the team's pusher to the stopped robot and put the cone inside its guide. Run the SAME dance recipe above, including `turn(90)`, with the pusher attached. Predict three drives, three turns and one D. The pusher must keep the cone upright within the guide through the turns; the cone slides on the floor, not fastened or carried.

Record complete drive-and-turn repeats before a tip, escape or loose mount (0–3). Stop for a failure and reset only once stopped. Keep SPEED = 200. Mentors rehearse the swept area and may approve a smaller positive turn on both kits; a wheel turn value is not a heading angle. Preserve turns. Compare one build change with the same cone, start, surface, speed and approved recipe. A hand test alone does not complete the task: each team must fit and test its attachment on the robot.

### Week 4: Cone challenge rematch

```python
for forward_deg, right_deg in route:
    await drive(forward_deg)
    await turn(right_deg)
await signal("D")
```

In [W04_cone_rematch.py](W04_cone_rematch.py), each route row supplies the forward move and the following turn in wheel degrees. Start with Cone 1. Which number changes how far the pusher reaches? Which earlier turn changes the heading toward Cone 2?

### Week 5: Stop at the delivery strip

For the short wall demonstration, use [W05_distance_demo.py](W05_distance_demo.py). Compare 150 and 200 mm from the same start. The floor-marker activity uses [W05_marker.py](W05_marker.py) and a separate reflection threshold.

```python
threshold = 40
reading = color_sensor.reflection(port.D)
if reading < threshold:
    await signal("M")
```

If dark reads 12 and light reads 76, is 44 a useful threshold? What happens if the threshold is below both readings?

Use the same marker program for the baseline and the loaded tipping-tray trial. It stops the drive at the strip. For the core delivery, tip the tray by hand after a full stop. For the stretch, a side lever and ramp tip the tray as the robot reaches the bay.

### Week 6 classroom crane

Open the [student starter](W06_crane_starter.py) and paste the whole file into a new SPIKE App 3 Python project. In `predict`, set `PREDICT_MM` to `100` and `1000` to get nominal angles of 6,139 and 61,388 motor degrees. Try the measured floor drop next. The editable settings also include `LIFT_MM`, `DROP_MM` and `MARKER_THRESHOLD`.

In `route`, test the supplied `seek_marker` helper with and without the black line while the winch stays idle. Then fill in `student_delivery`. Use the helper’s returned reason to decide whether to call the lowering helper. Start with the platform at carrying height and `LIFT_MM = 0`. Mentors can use the [complete program](W06_crane.py) to demonstrate and the [crane guide](../01_Instructor/Class_Preparation/W06_Crane_Guide.md) to set the tested travel limits.

### Week 7 Aim at the beacon

With the kit aligned to HOME, the supplied helper zeros yaw once. Positive classroom headings point right. In student_plan, map station names to headings. In aim_route, loop through the names, look up each target and await turn_to(target). Heading is relative to HOME. The provided mentor code measures yaw after short wheel moves and stops within tolerance. Compare with the fixed-wheel mode using the mat.

### Week 8 Color Discovery Race

Use the [student starter](W08_color_race_starter.py) to enter the three connected ports and complete make_collection and observe_color. The set stores unique color IDs and COLOR_NAMES gives their names. Black returns True to stop the supplied scan loop. Use logic, check, jog, measure and race modes in order. [Instructor guide](../01_Instructor/Class_Preparation/W08_color_race_Guide.md) · [Mentor reference](W08_color_race.py).

Sources: official SPIKE App Python help, LEGO Cart Control, and the Tufts CEEO SPIKE 3 documentation archive. See the research source list for links. The short programs and helper layer are original teaching materials.
