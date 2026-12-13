"""Regenerate the Week 7 SPIKE starter with the dictionary task open."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MENTOR = ROOT / "04_Python/W07_gyro.py"
STARTER = ROOT / "04_Python/W07_gyro_starter.py"


def starter_text(source):
    begin = source.index("def student_plan():")
    end = source.index("# Mentor helpers", begin)
    recipe = """def student_plan():
    headings = {"home": 0}
    # TODO: Add beacon 45, tower 90 and bridge -45 to the dictionary.
    # Once the sample works, add another station and put it in the route.
    route = ["beacon", "tower", "home"]
    return headings, route


async def aim_route(headings, route):
    # TODO: For each station in route, look up its heading in headings.
    # Await turn_to(target), then await show_heading(station, target) to check the aim.
    print("Write the station lookup and turn loop before running your route.")


"""
    return (source[:begin] + recipe + source[end:]).replace(
        "# Mentor reference.", "# Student starter.", 1)


if __name__ == "__main__":
    STARTER.write_text(starter_text(MENTOR.read_text(encoding="utf-8")), encoding="utf-8")
