# MechaRAMS YMCA | Week 6 | SPIKE App 3 Python
# Paste the whole file into a SPIKE Prime Python project.
from hub import port
import motor
import motor_pair
import runloop

DRIVER_TEETH = 12

def lift_degrees(height_mm, driven_teeth, drum_mm_per_turn):
    """Return the motor angle needed to raise the tray by height_mm."""
    # STUDENT: Trace this working example. Then try both gears and a new height.
    # Can you explain the units at each line?
    drum_turns = height_mm / drum_mm_per_turn
    motor_turns = drum_turns * driven_teeth / DRIVER_TEETH
    return round(motor_turns * 360)

# STUDENT RECIPE: use the same target when comparing the two gears.
target_mm = 8
gear_teeth = 20

# MENTOR SETUP: A left drive, B right drive, lift cable traced to a free port.
# Start every lift from the low mark with the cord taut. Support the tray
# before switching off power, lowering it by hand or changing gears.
MODE = "predict"  # predict, jog, lift, drive, together
LIFT_PORT = port.E  # Example only. Confirm on each robot.
UP_SIGN = 0  # 1 or -1 after a supervised jog.
DRUM_MM_PER_TURN = 60  # Sample for prediction. Replace with measured value.
TOP_DEGREES_20 = 0  # Enter conservative bench-approved angle.
TOP_DEGREES_36 = 0
WHEEL_DEGREES = 0  # Calibrate the approved floor route first.

PAIR = motor_pair.PAIR_1
LIFT_SPEED = 90
DRIVE_SPEED = 120
JOG_DEGREES = 15
JOG_SIGN = 1

async def raise_tray(angle, direction):
    result = await motor.run_for_degrees(
        LIFT_PORT, angle, LIFT_SPEED * direction, stop=motor.HOLD)
    print("Lift motor status:", result)

async def drive_forward():
    motor_pair.pair(PAIR, port.A, port.B)
    try:
        result = await motor_pair.move_for_degrees(
            PAIR, WHEEL_DEGREES, 0, velocity=DRIVE_SPEED)
        print("Drive motor status:", result)
    finally:
        motor_pair.stop(PAIR)

def main():
    if gear_teeth not in (20, 36):
        raise ValueError("Match gear_teeth to the mounted 20T or 36T gear")
    if target_mm <= 0 or DRUM_MM_PER_TURN <= 0:
        raise ValueError("Use a positive height and drum travel")
    angle = lift_degrees(target_mm, gear_teeth, DRUM_MM_PER_TURN)
    print("Target mm:", target_mm, "Gear teeth:", gear_teeth, "Motor degrees:", angle)
    if MODE == "predict":
        # STUDENT: Add a print(lift_degrees(...)) call here for the other gear.
        # Test both calls at a second height. What happens if you double it?
        return

    if MODE not in ("jog", "lift", "drive", "together"):
        raise ValueError("Choose predict, jog, lift, drive or together")
    if MODE in ("drive", "together") and not 1 <= WHEEL_DEGREES <= 720:
        raise ValueError("Enter a rehearsed wheel angle from 1 to 720 degrees")
    if MODE == "drive":
        runloop.run(drive_forward())
        return

    if LIFT_PORT in (port.A, port.B):
        raise ValueError("The lift must have its own port")
    if MODE == "jog":
        if JOG_SIGN not in (-1, 1):
            raise ValueError("Set JOG_SIGN to 1 or -1")
        runloop.run(raise_tray(JOG_DEGREES, JOG_SIGN))
        return

    limit = TOP_DEGREES_20 if gear_teeth == 20 else TOP_DEGREES_36
    if UP_SIGN not in (-1, 1) or not 1 <= angle <= limit <= 360:
        raise ValueError("Mentor: verify the lift direction and angle limit")
    if MODE == "lift":
        runloop.run(raise_tray(angle, UP_SIGN))
    else:
        # The run loop starts both bounded moves together.
        runloop.run(drive_forward(), raise_tray(angle, UP_SIGN))

main()
