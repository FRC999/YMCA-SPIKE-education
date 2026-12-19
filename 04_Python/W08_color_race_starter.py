# MechaRAMS / Cheshire YMCA | Week 8 Color Discovery Race | SPIKE App 3
# Student starter. Identify the three cables and complete the two functions.
from hub import port
import color
import color_sensor
import motor
import motor_pair
import runloop
import time

MODE = "logic"  # logic, check, jog, measure, race
LEFT_PORT = None  # TODO: actual left motor port
RIGHT_PORT = None  # TODO: actual right motor port
SENSOR_PORT = None  # TODO: actual color sensor port
FORWARD_SIGN = 1  # confirm direction in measure mode
SPEED = 200  # wheel degrees per second
SAMPLE_MS = 20  # delay between color readings, in milliseconds
MAX_TRAVEL_DEGREES = 0  # mentor enters a verified cutoff inside the runout

PAIR = motor_pair.PAIR_1
TIME_LIMIT_MS = 30000
COLOR_NAMES = {
    color.RED: "red", color.BLUE: "blue",
    color.GREEN: "green", color.YELLOW: "yellow",
}


def make_collection():
    # TODO: Return a new empty set for each run.
    raise ValueError("Write make_collection first.")


def observe_color(visited, detected):
    # TODO: Return True for black so the race loop stops.
    # TODO: If the reading is one of the keys in COLOR_NAMES, add it to visited.
    # TODO: Return False on all other readings so the robot keeps moving.
    raise ValueError("Write observe_color first.")


# Mentor support. Port choices and the recipe above are the student tasks.
def report(visited):
    names = [COLOR_NAMES[value] for value in COLOR_NAMES if value in visited]
    print("Distinct colors:", len(visited))
    print("Colors:", names)


def logic_check(show_results=True):
    seen = make_collection()
    if type(seen) is not set or seen:
        raise ValueError("Start with an empty set.")
    samples = (color.WHITE, color.RED, color.RED, color.BLUE,
               color.WHITE, color.GREEN, color.YELLOW)
    for detected in samples:
        if observe_color(seen, detected) is not False:
            raise ValueError("Keep driving across white and colored strips.")
    if seen != set(COLOR_NAMES):
        raise ValueError("Add each allowed color once using the set.")
    if observe_color(seen, color.BLACK) is not True or seen != set(COLOR_NAMES):
        raise ValueError("Black must signal stop and must not be added.")
    if show_results:
        report(seen)
        print("Logic check passed.")


def check_ports():
    allowed = (port.A, port.B, port.C, port.D, port.E, port.F)
    chosen = (LEFT_PORT, RIGHT_PORT, SENSOR_PORT)
    if any(value not in allowed for value in chosen) or len(set(chosen)) != 3:
        raise ValueError("Choose three different hub ports for left, right and sensor.")
    # These reads help find disconnected or mismatched devices.
    print("Left encoder:", motor.relative_position(LEFT_PORT))
    print("Right encoder:", motor.relative_position(RIGHT_PORT))
    print("Sensor:", color_sensor.color(SENSOR_PORT))


async def check_sensor():
    print("Hold white, each of the four colors and black under the stopped sensor.")
    for _ in range(32):
        detected = color_sensor.color(SENSOR_PORT)
        if detected == color.BLACK:
            print("BLACK / finish")
        elif detected == color.WHITE:
            print("WHITE / background")
        else:
            print(COLOR_NAMES.get(detected, "other"), detected)
        await runloop.sleep_ms(250)


async def jog():
    # Support both wheels above the floor before starting.
    for label, selected_port in (("Left", LEFT_PORT), ("Right", RIGHT_PORT)):
        print(label, "wheel")
        status = await motor.run_for_degrees(selected_port, 45, 120, stop=motor.BRAKE)
        if status != motor.READY:
            raise RuntimeError(label + " wheel did not complete jog.")
        await runloop.sleep_ms(700)


async def measure():
    # Measure 360 wheel degrees on a clear lane. Stop promptly if reversed.
    status = await motor_pair.move_for_degrees(
        PAIR, 360 * FORWARD_SIGN, 0, velocity=160, stop=motor.BRAKE)
    if status != motor.READY:
        raise RuntimeError("Measurement move did not complete.")


def traveled(left_start, right_start):
    left = abs(motor.relative_position(LEFT_PORT) - left_start)
    right = abs(motor.relative_position(RIGHT_PORT) - right_start)
    return max(left, right)


async def race():
    if not 120 <= SPEED <= 500 or not 10 <= SAMPLE_MS <= 100:
        raise ValueError("Use speed 120-500 and sample delay 10-100 ms.")
    if type(MAX_TRAVEL_DEGREES) is not int or not 300 <= MAX_TRAVEL_DEGREES <= 4500:
        raise ValueError("Enter the mentor-approved travel cutoff before racing.")
    logic_check(show_results=False)
    if color_sensor.color(SENSOR_PORT) != color.WHITE:
        raise ValueError("Start with the color sensor over white paper.")
    visited = make_collection()
    left_start = motor.relative_position(LEFT_PORT)
    right_start = motor.relative_position(RIGHT_PORT)
    started = time.ticks_ms()
    reached_black = False
    try:
        motor_pair.move(PAIR, 0, velocity=FORWARD_SIGN * SPEED, acceleration=400)
        while (time.ticks_diff(time.ticks_ms(), started) < TIME_LIMIT_MS
               and traveled(left_start, right_start) < MAX_TRAVEL_DEGREES):
            detected = color_sensor.color(SENSOR_PORT)
            if observe_color(visited, detected):
                reached_black = True
                break
            await runloop.sleep_ms(SAMPLE_MS)
    finally:
        motor_pair.stop(PAIR, stop=motor.BRAKE)
    elapsed_ms = time.ticks_diff(time.ticks_ms(), started)
    await runloop.sleep_ms(200)
    report(visited)
    print("Finish detected:", reached_black)
    print("Sensor still on black:", color_sensor.color(SENSOR_PORT) == color.BLACK)
    print("Elapsed seconds (program estimate):", elapsed_ms / 1000)


async def main():
    if MODE not in ("logic", "check", "jog", "measure", "race"):
        raise ValueError("Choose logic, check, jog, measure or race.")
    if MODE == "logic":
        logic_check()
        return
    check_ports()
    if MODE == "check":
        await check_sensor()
        return
    if MODE == "jog":
        await jog()
        return
    if FORWARD_SIGN not in (-1, 1):
        raise ValueError("Verify the straight-ahead direction.")
    motor_pair.pair(PAIR, LEFT_PORT, RIGHT_PORT)
    if MODE == "measure":
        try:
            await measure()
        finally:
            motor_pair.stop(PAIR, stop=motor.BRAKE)
    else:
        await race()


runloop.run(main())
