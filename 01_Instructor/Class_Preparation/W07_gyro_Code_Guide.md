# Week 7 gyro code guide

**Aim at the beacon · Instructor reference**

Use the [mentor program](../../04_Python/W07_gyro.py) to calibrate and demonstrate. Give students a separate [starter project](../../04_Python/W07_gyro_starter.py) for their route. Paste each entire file into a SPIKE App 3 Python project. The [build and setup guide](W07_gyro_Build_Guide.md) shows how to fit the sight and read the angle mat.

## What students write

In `student_plan()`, complete the dictionary from the mat. It pairs a station name with a **heading in chassis degrees relative to HOME**. The route list gives the visit order. In `aim_route()`, loop through the list, look up each heading, wait for the turn, then report the result.

```python
headings = {"home": 0, "beacon": 45, "tower": 90, "bridge": -45}
route = ["beacon", "tower", "home"]

# In aim_route(headings, route)
for station in route:
    target = headings[station]
    await turn_to(target)
    await show_heading(station, target)
```

| Name | Meaning |
| --- | --- |
| `headings` | Dictionary. Each key is a station name and each value is a whole-number heading from −90° to +90°. |
| `route` | List of one to six keys. Its order sets the visit order. A name can occur more than once. |
| `station` and `target` | Current name and its looked-up angle. `headings["tower"]` gives `90`. |

**Trace it aloud.** From HOME (0°) the robot turns about 45° right to reach `beacon`. It turns about another 45° right to reach `tower`, then about 90° left to return to `home`. Each target uses the same zero. Adding a station means adding a key and a heading to the dictionary, then placing the key in the route.

## What the provided helpers do

`zero_heading()` uses the upward face of the level hub and resets yaw once when a run begins. `raw_yaw()` reads the first tilt angle and divides by 10 to turn tenths of a degree into degrees. `heading()` applies the observed yaw sign so positive means right in the lesson.

`turn_to(target)` reads the current heading and computes `error = target - current`. Its sign picks the turn direction. The helper asks for a short wheel move, reads the gyro again, and repeats until the heading is close enough or a stop condition is reached. `show_heading()` prints the station, target and measured heading, then pauses two seconds for an observer to read the mat.

<!-- pagebreak -->

## Calibrate each SparkBot

Center the drive axle on the mat pivot, face HOME and keep the robot still as each run starts. Use port A for the left wheel and B for the right. Start with the mentor program and record settings for Kit A and Kit B separately.

| `MODE` | What to run and record |
| --- | --- |
| `"read"` | Wheels stay idle. After the Console prompt, gently turn the robot right by hand. If raw yaw rises from zero, enter `YAW_RIGHT_SIGN = 1`. If it falls, enter `-1`. Confirm the opposite response left. |
| `"jog"` | Try `WHEEL_RIGHT_SIGN = 1`. This commands a brief 18 wheel-degree pivot. If the robot turns left, use `-1` and repeat. The two signs are measured separately. |
| `"wheel"` | Return to HOME. Try `WHEEL_QUARTER_TURN = 120` as a first command, then measure the physical turn on the mat. Adjust the wheel command until it aims near +90°. |
| `"gyro"` | Return to HOME and check a +90° turn using gyro feedback. Compare the final Console heading with the independent sight reading. |
| `"route"` | From HOME, rehearse the mentor route at +45°, +90° and 0°. Copy the tested kit settings to its student project and set its mode to `"route"`. |

**Wheel calibration example.** If 120 wheel degrees turn the chassis about 60°, estimate `120 × 90 ÷ 60 = 180` wheel degrees for the next test. Reset at HOME and measure again. Use this estimate only after getting a clear right turn. The code accepts wheel commands from 30 to 420. `WHEEL_QUARTER_TURN` applies only to the wheel-only comparison.

| Setting | Published value | What to do |
| --- | --- | --- |
| `MODE` | `"read"` | Select the test in the order above. |
| `YAW_RIGHT_SIGN` | `0` | Replace with the result of the hand turn, `1` or `-1`. |
| `WHEEL_RIGHT_SIGN` | `0` | Replace with the result of the powered jog, `1` or `-1`. |
| `WHEEL_QUARTER_TURN` | `0` | Enter the kit's calibrated wheel command. |
| `SPEED` | `130` | Wheel degrees per second. Keep the same value for both methods. If the robot slips or overshoots repeatedly, try a lower speed and rehearse both methods again. |
| `TOLERANCE` | `3` | Allowed gyro error in chassis degrees. Use the default for rehearsal. The classroom mat check allows a miss of up to 5°. |
| `MAX_MOVES` | `48` | Maximum short moves for one gyro turn. Keep the default and diagnose a timeout before tuning. |

**Setup record**

| Kit | Yaw sign | Jog sign | Wheel command | Wheel / gyro on mat | Route pass |
| --- | --- | --- | --- | --- | --- |
| A | ______ | ______ | ______ | ______ / ______ | ______ |
| B | ______ | ______ | ______ | ______ / ______ | ______ |

<!-- pagebreak -->

## Interpret readings and fix a missed turn

| What you see | What to check or adjust |
| --- | --- |
| Console shows `Unknown station` before motion. | Match spelling and case in `route` and `headings`. This is expected in the untouched starter until students add the missing keys. |
| Wheel-only test misses +90° but gyro aims correctly. | Recalibrate `WHEEL_QUARTER_TURN` using the measured mat angle. Keep the same kit, floor, sight, starting position and speed for the comparison. |
| Robot turns the wrong way or reports it moved away from target. | Stop and return to HOME. Repeat the hand-turn sign check and powered jog separately. Trace ports A and B and verify the hub is level and firmly attached. |
| Gyro reports near target, but the sight shows a different heading. | Check the two-pin sight, read the marks from directly above, and zero while the robot is still and squared to HOME. Reset a trial if the axle midpoint moves more than about 10 mm. |
| Gyro rocks across the target, drifts or stops before reaching it. | Rehearse on a flat, grippy surface. Check for a loose hub, blocked wheel, loose sight or wheel slip. If it still overshoots, try 110 wheel degrees per second and rehearse both methods again. Keep `MAX_MOVES` at 48 while diagnosing. |
| Console reports a wheel move did not finish. | Clear the wheel path and check motor plugs, tires and power. Return to HOME before restarting. |

**Read two measurements.** At a +90° target, a gyro reading of +87.2° is 2.8° from target, within the code's 3° tolerance. If the nearest mat tick is +85°, record a **5° physical miss**. The mat reading is the evidence for comparing wheel and gyro trials.

### Mentor-only details

`PAIR` is the motor-pair slot. The helper uses full steering (`100`) for an in-place pivot, braking at the end of each wheel move. `current` and `measured` are successive chassis headings. `step` is a wheel command of 24° when the chassis error is greater than 22°, or 6° near the target. `direction` is the sign of the requested correction. Those values are provided so the class can focus on the dictionary.

The gyro helper stops if a short move changes the heading more than 2° in the opposite direction, if a heading beyond 115° would require another correction, or if the move limit is exhausted while outside tolerance. After a fault, start a fresh run from HOME. It also brakes when the program exits a powered run.

**For Week 8.** Reopen the saved route with its assigned kit and sight. Keep the class target values in the dictionary and preserve the tested kit settings. Rehearse from HOME on the actual mat. Bring the earlier measured result for the team to explain.

[SPIKE App 3 motion sensor reference](https://tuftsceeo.github.io/SPIKEPythonDocs/SPIKE3.html#motion_sensor)
