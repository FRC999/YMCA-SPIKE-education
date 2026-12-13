# MechaRAMS / Cheshire YMCA | Week 7 Aim at the Beacon | SPIKE App 3
# Student starter. Paste the whole file into a SPIKE Prime Python project.
from hub import motion_sensor, port
import motor
import motor_pair
import runloop

MODE = "read"  # read, jog, wheel, gyro, route
# See the setup guide before enabling turns on the floor.
YAW_RIGHT_SIGN = 0  # +1 if raw yaw rises when turned right by hand, else -1
WHEEL_RIGHT_SIGN = 0  # start with +1 in jog; change to -1 if jog turns left
WHEEL_QUARTER_TURN = 0  # measured command for a wheel-only 90-degree right turn

PAIR = motor_pair.PAIR_1
SPEED = 130  # wheel degrees per second
TOLERANCE = 3  # chassis heading degrees
MAX_MOVES = 48


def student_plan():
    headings = {"home": 0}
    # TODO: Add beacon 45, tower 90 and bridge -45 to the dictionary.
    # Once the sample works, add another station and put it in the route.
    route = ["beacon", "tower", "home"]
    return headings, route


async def aim_route(headings, route):
    # TODO: For each station in route, look up its heading in headings.
    # Await turn_to(target), then await show_heading(station, target) to check the aim.
    print("Write the station lookup and turn loop before running your route.")


# Mentor helpers
async def show_heading(station, target):
    print(station, "target:", target, "gyro:", heading())
    await runloop.sleep_ms(2000)  # give the observer time to read the mat


def raw_yaw():
    return motion_sensor.tilt_angles()[0] / 10


async def zero_heading():
    # The robot must be on a level mat and held still during startup.
    motion_sensor.set_yaw_face(motion_sensor.up_face())
    await runloop.sleep_ms(300)
    motion_sensor.reset_yaw(0)
    await runloop.sleep_ms(100)


def heading():
    return raw_yaw() * YAW_RIGHT_SIGN


async def move_wheels(signed_degrees):
    # In-place pivot: steering 100 drives the paired wheels in opposite directions.
    status = await motor_pair.move_for_degrees(
        PAIR, signed_degrees * WHEEL_RIGHT_SIGN, 100,
        velocity=SPEED, stop=motor.BRAKE, acceleration=400, deceleration=400)
    if status != motor.READY:
        raise RuntimeError("The wheel move did not finish. Reset at HOME.")
    await runloop.sleep_ms(100)


async def turn_to(target):
    current = heading()
    for _ in range(MAX_MOVES):
        error = target - current
        if abs(error) <= TOLERANCE:
            return
        if abs(current) > 115:
            raise RuntimeError("Outside the turning area. Reset at HOME.")
        step = 24 if abs(error) > 22 else 6
        direction = 1 if error > 0 else -1
        await move_wheels(direction * step)
        measured = heading()
        if (measured - current) * direction < -2:
            raise RuntimeError("Turn moved away from target. Check both signs.")
        current = measured
    if abs(target - current) > TOLERANCE:
        raise RuntimeError("Target not reached. Reset at HOME.")


def check_route(headings, route):
    if not 1 <= len(route) <= 6:
        raise ValueError("Choose 1 to 6 station names.")
    for station in route:
        if station not in headings:
            raise ValueError("Unknown station: " + str(station))
        angle = headings[station]
        if type(angle) is not int or not -90 <= angle <= 90:
            raise ValueError("Use whole-number headings from -90 to 90 degrees.")


async def main():
    if MODE not in ("read", "jog", "wheel", "gyro", "route"):
        raise ValueError("Choose read, jog, wheel, gyro or route.")
    if MODE == "read":
        await zero_heading()
        print("Now turn the robot gently to the right by hand.")
        for _ in range(24):
            print("Raw yaw in degrees:", raw_yaw())
            await runloop.sleep_ms(250)
        return
    if WHEEL_RIGHT_SIGN not in (-1, 1):
        raise ValueError("Set the jog sign before making a powered turn.")
    if MODE in ("wheel", "gyro", "route") and YAW_RIGHT_SIGN not in (-1, 1):
        raise ValueError("Read yaw by hand and record its right-turn sign first.")
    if MODE == "wheel" and not 30 <= WHEEL_QUARTER_TURN <= 420:
        raise ValueError("Set the rehearsed wheel-only turn before using wheel mode.")
    if MODE == "route":
        headings, route = student_plan()
        check_route(headings, route)
    motor_pair.pair(PAIR, port.A, port.B)
    try:
        await zero_heading()
        if MODE == "jog":
            await move_wheels(18)
        elif MODE == "wheel":
            await move_wheels(WHEEL_QUARTER_TURN)
        elif MODE == "gyro":
            await turn_to(90)
        else:
            await aim_route(headings, route)
        print("Raw yaw:", raw_yaw(), "Right-positive heading:", heading())
    finally:
        motor_pair.stop(PAIR, stop=motor.BRAKE)


runloop.run(main())
