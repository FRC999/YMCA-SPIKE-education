"""Regenerate the capstone starter with ports and decision functions open."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MENTOR = ROOT / "04_Python/W08_color_race.py"
STARTER = ROOT / "04_Python/W08_color_race_starter.py"


def starter_text(source):
    start = source.index("def make_collection():")
    stop = source.index("# Mentor support", start)
    recipe = """def make_collection():
    # TODO: Return a new empty set for each run.
    raise ValueError("Write make_collection first.")


def observe_color(visited, detected):
    # TODO: Return True for black so the race loop stops.
    # TODO: If the reading is one of the keys in COLOR_NAMES, add it to visited.
    # TODO: Return False on all other readings so the robot keeps moving.
    raise ValueError("Write observe_color first.")


"""
    return (source[:start] + recipe + source[stop:]).replace(
        "# Completed mentor reference. Verify each kit's physical configuration.",
        "# Student starter. Identify the three cables and complete the two functions.", 1
    ).replace("LEFT_PORT = port.A", "LEFT_PORT = None  # TODO: actual left motor port", 1
    ).replace("RIGHT_PORT = port.B", "RIGHT_PORT = None  # TODO: actual right motor port", 1
    ).replace("SENSOR_PORT = port.F", "SENSOR_PORT = None  # TODO: actual color sensor port", 1)


if __name__ == "__main__":
    STARTER.write_text(starter_text(MENTOR.read_text(encoding="utf-8")), encoding="utf-8")
