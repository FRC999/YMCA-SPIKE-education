# MechaRAMS / Cheshire YMCA | Week 7 Robot Plotter | SPIKE App 3
# Student starter. Paste the entire file into a SPIKE Prime Python project.
# Follow the build guide before any powered test. Set up each kit separately.
from hub import port
import motor
import motor_pair
import runloop

MODE = "read"  # read, pen, measure, plot
PEN_UP = None  # absolute motor degree from read; enter on each kit
PEN_DOWN = None  # absolute motor degree from read; enter on each kit
FORWARD_SIGN = 1  # verify in measure with the holder removed
DRIVE_MM_PER_360 = 0  # mean measured mm from three 360-wheel-degree runs

LEFT = port.A
RIGHT = port.B
PEN = port.E
PAIR = motor_pair.PAIR_1
PEN_SPEED = 100  # motor degrees per second
DRIVE_SPEED = 160  # wheel degrees per second
REFERENCE_MM = 176  # reference circumference for the pattern's wheel degrees
MAX_ROUTE = 450  # reference wheel degrees, about 220 mm on the mat
POSITION_TOLERANCE = 4  # motor degrees


def student_pattern():
    patterns = {
        "sample": [("draw", 90), ("gap", 45), ("draw", 90)],
        "sos": [
            ("draw", 18), ("gap", 12), ("draw", 18), ("gap", 12), ("draw", 18),
            ("gap", 27),
            ("draw", 45), ("gap", 12), ("draw", 45), ("gap", 12), ("draw", 45),
            ("gap", 27),
            ("draw", 18), ("gap", 12), ("draw", 18), ("gap", 12), ("draw", 18),
        ],
    }
    # After the sample passes, try "sos" or add your own key and command list.
    return patterns["sample"]


async def draw_pattern(pattern):
    # TODO: Make a dictionary called pen_actions. Map "draw" to pen_down
    # and "gap" to pen_up. Store the names without parentheses.
    # Loop over action, degrees in pattern. Look up pen_actions[action]
    # and await the function you found.
    # In either case, await drive(degrees) inside the loop.
    # After the loop, await pen_up().
    print("Write the command loop before plotting.")


# Mentor helpers. Keep these when copying the project to a kit.
def angle_from(origin, target):
    return (target - origin + 180) % 360 - 180


def check_pen():
    if (type(PEN_UP) is not int or type(PEN_DOWN) is not int or
            not -180 <= PEN_UP <= 359 or not -180 <= PEN_DOWN <= 359):
        raise ValueError("Record the two absolute pen angles in read mode.")
    stroke = angle_from(PEN_UP, PEN_DOWN)
    if not 6 <= abs(stroke) <= 22:
        raise ValueError("Use a pen stroke of 6-22 motor degrees.")
    return stroke


def check_route(pattern):
    if not pattern:
        raise ValueError("Put at least one command in your list.")
    total = 0
    for action, degrees in pattern:
        if action not in ("draw", "gap") or type(degrees) is not int or degrees < 10:
            raise ValueError("Use draw or gap with at least 10 wheel degrees.")
        total += degrees
    if total > MAX_ROUTE:
        raise ValueError("Keep the total at 450 wheel degrees or less.")


async def set_pen(target):
    stroke = check_pen()
    offset = angle_from(PEN_UP, motor.absolute_position(PEN))
    if not min(0, stroke) - POSITION_TOLERANCE <= offset <= max(0, stroke) + POSITION_TOLERANCE:
        raise ValueError("Stop and set the arm at the marked UP position.")
    status = await motor.run_to_absolute_position(
        PEN, target % 360, PEN_SPEED, stop=motor.HOLD,
        acceleration=300, deceleration=300)
    if (status != motor.READY or
            abs(angle_from(target, motor.absolute_position(PEN))) > POSITION_TOLERANCE):
        raise RuntimeError("Pen missed its position. Stop and check the holder.")
    await runloop.sleep_ms(200)


async def pen_up():
    await set_pen(PEN_UP)


async def pen_down():
    await set_pen(PEN_DOWN)


async def drive_raw(wheel_degrees):
    status = await motor_pair.move_for_degrees(
        PAIR, FORWARD_SIGN * wheel_degrees, 0, velocity=DRIVE_SPEED,
        stop=motor.BRAKE, acceleration=400, deceleration=400)
    if status != motor.READY:
        raise RuntimeError("Drive move stopped early. Check the wheels and paper.")


async def drive(reference_degrees):
    wheel_degrees = round(reference_degrees * REFERENCE_MM / DRIVE_MM_PER_360)
    await drive_raw(wheel_degrees)


async def main():
    if MODE == "read":
        print("Motor E absolute angle:", motor.absolute_position(PEN))
        return
    if MODE == "pen":
        # Test on scrap with the wheels stationary.
        await pen_up()
        await pen_down()
        await pen_up()
        return
    if MODE not in ("measure", "plot"):
        raise ValueError("Choose read, pen, measure or plot.")
    if FORWARD_SIGN not in (-1, 1):
        raise ValueError("Set FORWARD_SIGN to -1 or +1.")
    pattern = None
    if MODE == "plot":
        if not 100 <= DRIVE_MM_PER_360 <= 250:
            raise ValueError("Enter the measured mm per 360 wheel degrees.")
        pattern = student_pattern()
        check_route(pattern)
        check_pen()
    motor_pair.pair(PAIR, LEFT, RIGHT)
    try:
        if MODE == "measure":
            # Remove the clip-on holder before this drive-only test.
            await drive_raw(360)
        else:
            await pen_up()
            await draw_pattern(pattern)
    finally:
        motor_pair.stop(PAIR, stop=motor.BRAKE)


runloop.run(main())
