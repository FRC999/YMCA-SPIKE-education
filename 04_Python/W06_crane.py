# MechaRAMS YMCA | Week 6 classroom crane | SPIKE App 3 Python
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
    """Return the whole motor degrees for the requested rise."""
    drum_turns = height_mm / thread_mm_per_turn
    motor_turns = drum_turns * GEAR_RATIO
    return round(motor_turns * 360)


# STUDENT RECIPE: Predict a rise, run the calculation, and explain its return value.
TARGET_MM = 8

# MENTOR SETTINGS: fill these in for each assembled robot after a bench rehearsal.
MODE = "predict"  # predict, jog, lift, route, deliver
LEFT_PORT = port.A
RIGHT_PORT = port.B
WINCH_PORT = port.E  # Confirmed on the assembled crane.
COLOR_PORT = port.F
THREAD_MM_PER_TURN = 0
UP_SIGN = -1  # Bench crane: -1 winds in/up, +1 pays out/down. Verify per kit.
FORWARD_SIGN = 0  # +1 or -1 toward the floor marker
MARKER_THRESHOLD = 0  # midpoint between measured dark and light readings
DRIVE_STEP_LIMIT = 0  # rehearse a bounded approach with empty runout
MAX_RAISE_DEGREES = 0
MAX_LOWER_DEGREES = 0  # maximum total unwind from the raised position
EXTRA_PAYOUT_DEGREES = 0  # only the small additional travel tested at touchdown
JOG_SIGN = -1
JOG_DEGREES = 15  # keep small for the first empty-tray test

PAIR = motor_pair.PAIR_1
STEP_DEGREES = 12  # about 6 mm on 56 mm wheels; verify on the actual field
DRIVE_SPEED = 120
LIFT_SPEED = 800  # Motor degrees per second, stable in the bench lift test.


async def move_winch(degrees, direction):
    status = await motor.run_for_degrees(
        WINCH_PORT, degrees, LIFT_SPEED * direction, stop=motor.HOLD)
    print("Winch status:", status)
    return status == motor.READY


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


async def stop_and_unload(angle, lift_state):
    reason = await seek_marker(lift_state)
    print("Drive stopped:", reason)
    if reason != "marker":
        print("Support the tray and reset with a mentor.")
        return

    # A marker can arrive before the raise completes. The wheels stay stopped.
    while lift_state[0] is None:
        await runloop.sleep_ms(20)
    if not lift_state[0]:
        print("Lift failed. Support the tray and reset with a mentor.")
        return
    payout = angle + EXTRA_PAYOUT_DEGREES
    if await move_winch(payout, -UP_SIGN):
        print("Payout complete. Did the cube unload?")
    else:
        print("Lowering interrupted. Support the tray and check for a jam.")


async def check_route():
    print("Drive stopped:", await seek_marker([None]))


def main():
    if MODE not in ("predict", "jog", "lift", "route", "deliver"):
        raise ValueError("Choose predict, jog, lift, route or deliver")
    if MODE in ("predict", "lift", "deliver"):
        travel = THREAD_MM_PER_TURN or NOMINAL_MM_PER_TURN
        if TARGET_MM <= 0 or travel <= 0:
            raise ValueError("Use a positive target and thread travel")
        angle = lift_degrees(TARGET_MM, travel)
        print("Ratio:", GEAR_RATIO, "Target mm:", TARGET_MM, "Motor degrees:", angle)
        if MODE == "predict":
            if not THREAD_MM_PER_TURN:
                print("Nominal thread travel:", round(travel, 1), "mm per drum turn")
            return
        if UP_SIGN not in (-1, 1) or not 1 <= angle <= MAX_RAISE_DEGREES:
            raise ValueError("Enter the winding sign and tested raise limit")

    if MODE in ("jog", "lift", "deliver") and (WINCH_PORT is None or WINCH_PORT in (LEFT_PORT, RIGHT_PORT)):
        raise ValueError("Trace the winch cable and enter its own port")
    if MODE == "jog":
        if JOG_SIGN not in (-1, 1) or not 1 <= JOG_DEGREES <= max(15, MAX_RAISE_DEGREES):
            raise ValueError("Set a winding sign and a jog angle within tested travel")
        runloop.run(move_winch(JOG_DEGREES, JOG_SIGN))
        return
    if MODE == "lift":
        runloop.run(move_winch(angle, UP_SIGN))
        return

    if LEFT_PORT == RIGHT_PORT or COLOR_PORT is None or COLOR_PORT in (LEFT_PORT, RIGHT_PORT, WINCH_PORT):
        raise ValueError("Trace the two wheel motors and the color sensor to distinct ports")
    if FORWARD_SIGN not in (-1, 1) or not 1 <= MARKER_THRESHOLD <= 99 or not 1 <= DRIVE_STEP_LIMIT <= 60:
        raise ValueError("Enter a tested drive direction, light threshold and step limit")
    if MODE == "deliver" and not 0 <= EXTRA_PAYOUT_DEGREES <= MAX_LOWER_DEGREES - angle:
        raise ValueError("Check total payout against the tested lower limit")
    if not light_at_start():
        print("Start with the sensor above the light lane. Check the port and threshold.")
        return

    motor_pair.pair(PAIR, LEFT_PORT, RIGHT_PORT)
    if MODE == "route":
        runloop.run(check_route())
    else:
        lift_state = [None]  # pending until the lift returns True (ready) or False (fault)
        runloop.run(lift_on_departure(angle, lift_state), stop_and_unload(angle, lift_state))


main()
