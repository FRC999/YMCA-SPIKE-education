# MechaRAMS YMCA | Week 6 student starter | SPIKE App 3 Python
# Generated from W06_crane.py. Edit your own copy in the SPIKE App.
# Paste the whole file into one SPIKE Python project. Predict mode is motionless.
from hub import port
from math import pi
import color_sensor
import motor
import motor_pair
import runloop

DRIVER_TEETH = 12
DRIVEN_TEETH = 36
GEAR_RATIO = DRIVEN_TEETH / DRIVER_TEETH
BUSH_DIAMETER_MM = 5.6  # Nominal center barrel, from the LDraw 3713 geometry.
NOMINAL_MM_PER_TURN = pi * BUSH_DIAMETER_MM


def lift_degrees(height_mm, thread_mm_per_turn):
    """Return the whole winch motor degrees for vertical travel."""
    drum_turns = height_mm / thread_mm_per_turn
    motor_turns = drum_turns * GEAR_RATIO
    return round(motor_turns * 360)


# STUDENT SETTINGS: use millimeters. Try 100 (10 cm), then 1000 (1 m).
PREDICT_MM = 100  # Calculation only. Does not set how far the robot moves.
LIFT_MM = 0  # Start with the platform already at carrying height.
DROP_MM = 8  # Distance from the carrying position to the landing surface.
MARKER_THRESHOLD = 0  # Set between the measured dark and light readings.
MODE = "predict"  # predict, jog, lift, lower, route or deliver


# STUDENT RECIPE: Write the drive, black-line decision and drop here.
async def student_delivery(lift_state, payout):
    # TODO 1: Await seek_marker(lift_state) and save the returned stop reason.
    # TODO 2: Decide if the returned reason confirms a black-line stop.
    # TODO 3: Only after confirmation, await lower_after_raise(lift_state, payout).
    print("Complete student_delivery before running the delivery.")


# MENTOR SETTINGS: fill these in for each assembled robot after a bench rehearsal.
LEFT_PORT = port.A
RIGHT_PORT = port.B
WINCH_PORT = port.E  # Confirmed on the assembled crane.
COLOR_PORT = port.F
THREAD_MM_PER_TURN = 0
UP_SIGN = -1  # Bench crane: -1 winds in/up, +1 pays out/down. Verify per kit.
FORWARD_SIGN = 0  # +1 or -1 toward the floor marker
DRIVE_STEP_LIMIT = 0  # rehearse a bounded approach with empty runout
MAX_RAISE_DEGREES = 0
MAX_LOWER_DEGREES = 0  # maximum tested unwind from the carrying position
EXTRA_PAYOUT_DEGREES = 0  # optional slack for the release, included in the limit
JOG_SIGN = -1
JOG_DEGREES = 15  # keep small for the first empty-tray test

PAIR = motor_pair.PAIR_1
STEP_DEGREES = 12  # about 6 mm on 56 mm wheels; verify on the actual field
DRIVE_SPEED = 120
LIFT_SPEED = 800  # Motor degrees per second, stable in the bench lift test.
WINCH_CHUNK_DEGREES = 3600  # Split longer moves and check the motor after each segment.


async def move_winch(degrees, direction):
    while degrees > 0:
        segment = min(degrees, WINCH_CHUNK_DEGREES)
        status = await motor.run_for_degrees(
            WINCH_PORT, segment, LIFT_SPEED * direction, stop=motor.HOLD)
        if status != motor.READY:
            print("Winch fault:", status)
            return False
        degrees -= segment
    return True


def light_at_start():
    reading = color_sensor.reflection(COLOR_PORT)
    print("Start reflection:", reading)
    return MARKER_THRESHOLD <= reading <= 100


async def seek_marker(lift_state):
    """Advance in short steps and return the reason we stopped."""
    try:
        for step in range(DRIVE_STEP_LIMIT):
            if lift_state[0] is False:
                return "lift fault"
            status = await motor_pair.move_for_degrees(
                PAIR, STEP_DEGREES * FORWARD_SIGN, 0, velocity=DRIVE_SPEED)
            if status != motor.READY:
                return "drive fault"
            reading = color_sensor.reflection(COLOR_PORT)
            print("Reflection:", reading)
            if not 0 <= reading <= 100:
                return "sensor fault"
            if reading < MARKER_THRESHOLD:
                motor_pair.stop(PAIR)
                await runloop.sleep_ms(60)
                check = color_sensor.reflection(COLOR_PORT)
                if 0 <= check < MARKER_THRESHOLD:
                    return "marker"
                return "unconfirmed marker"
        return "travel limit"
    finally:
        motor_pair.stop(PAIR)


async def lift_on_departure(angle, lift_state):
    try:
        lift_state[0] = await move_winch(angle, UP_SIGN)
    finally:
        if lift_state[0] is None:
            lift_state[0] = False


async def lower_after_raise(lift_state, payout):
    # A marker can arrive before the raise completes. The wheels stay stopped.
    while lift_state[0] is None:
        await runloop.sleep_ms(20)
    if not lift_state[0]:
        print("Lift failed. Support the tray and reset with a mentor.")
        return
    if await move_winch(payout, -UP_SIGN):
        print("Payout complete. Did the cube unload?")
    else:
        print("Lowering interrupted. Support the tray and check for a jam.")


async def check_route():
    print("Drive stopped:", await seek_marker([None]))


def main():
    if MODE not in ("predict", "jog", "lift", "lower", "route", "deliver"):
        raise ValueError("Choose predict, jog, lift, lower, route or deliver")
    travel = THREAD_MM_PER_TURN or NOMINAL_MM_PER_TURN
    if MODE == "predict":
        if PREDICT_MM <= 0 or travel <= 0:
            raise ValueError("Use a positive target and thread travel")
        print("Ratio:", GEAR_RATIO, "Target mm:", PREDICT_MM,
              "Motor degrees:", lift_degrees(PREDICT_MM, travel))
        print("Thread mm/turn:", round(travel, 1))
        return

    if MODE != "route" and (WINCH_PORT is None or WINCH_PORT in (LEFT_PORT, RIGHT_PORT)):
        raise ValueError("Trace the winch cable and enter its own port")
    if MODE == "jog":
        if JOG_SIGN not in (-1, 1) or not 1 <= JOG_DEGREES <= max(15, MAX_RAISE_DEGREES):
            raise ValueError("Set a winding sign and a jog angle within tested travel")
        runloop.run(move_winch(JOG_DEGREES, JOG_SIGN))
        return
    if MODE != "route" and (travel <= 0 or UP_SIGN not in (-1, 1)):
        raise ValueError("Enter the winding sign and a positive winding rate")
    if MODE in ("lift", "deliver"):
        angle = lift_degrees(LIFT_MM, travel)
        if LIFT_MM < 0 or not 0 <= angle <= MAX_RAISE_DEGREES or (angle == 0 and LIFT_MM != 0):
            raise ValueError("Check the requested raise against the tested limit")
    if MODE in ("lower", "deliver"):
        drop_angle = lift_degrees(DROP_MM, travel)
        payout = drop_angle + EXTRA_PAYOUT_DEGREES
        if DROP_MM <= 0 or drop_angle < 1 or EXTRA_PAYOUT_DEGREES < 0 or payout > MAX_LOWER_DEGREES:
            raise ValueError("Check the requested drop and slack against the tested payout limit")
    if MODE == "lift":
        runloop.run(move_winch(angle, UP_SIGN))
        return
    if MODE == "lower":
        runloop.run(move_winch(payout, -UP_SIGN))
        return

    if LEFT_PORT == RIGHT_PORT or COLOR_PORT is None or COLOR_PORT in (LEFT_PORT, RIGHT_PORT, WINCH_PORT):
        raise ValueError("Trace the two wheel motors and the color sensor to distinct ports")
    if FORWARD_SIGN not in (-1, 1) or not 1 <= MARKER_THRESHOLD <= 99 or not 1 <= DRIVE_STEP_LIMIT <= 60:
        raise ValueError("Enter a tested drive direction, light threshold and step limit")
    if not light_at_start():
        print("Start with the sensor above the light lane. Check the port and threshold.")
        return

    motor_pair.pair(PAIR, LEFT_PORT, RIGHT_PORT)
    if MODE == "route":
        runloop.run(check_route())
    elif angle > 0:
        lift_state = [None]  # pending until the lift returns True (ready) or False (fault)
        runloop.run(lift_on_departure(angle, lift_state), student_delivery(lift_state, payout))
    else:
        runloop.run(student_delivery([True], payout))  # platform already at carrying height


main()
