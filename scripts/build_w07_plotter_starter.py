"""Copy the mentor setup and helpers while leaving the class loop open."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MENTOR = ROOT / "04_Python/W07_plotter.py"
STARTER = ROOT / "04_Python/W07_plotter_starter.py"


def starter_text(source):
    header = "# Mentor reference. Paste the entire file into a SPIKE Prime Python project."
    student_header = "# Student starter. Paste the entire file into a SPIKE Prime Python project."
    begin = source.index("async def draw_pattern(pattern):")
    end = source.index("# Mentor helpers", begin)
    todo = """async def draw_pattern(pattern):
    # TODO: Make a dictionary called pen_actions. Map "draw" to pen_down
    # and "gap" to pen_up. Store the names without parentheses.
    # Loop over action, degrees in pattern. Look up pen_actions[action]
    # and await the function you found.
    # In either case, await drive(degrees) inside the loop.
    # After the loop, await pen_up().
    print("Write the command loop before plotting.")


"""
    return (source[:begin] + todo + source[end:]).replace(header, student_header, 1)


if __name__ == "__main__":
    STARTER.write_text(starter_text(MENTOR.read_text(encoding="utf-8")), encoding="utf-8")
