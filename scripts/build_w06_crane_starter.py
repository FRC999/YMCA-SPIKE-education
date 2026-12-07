"""Make the self-contained SPIKE starter from the Week 6 mentor program."""

from pathlib import Path
import re


PYTHON_DIR = Path(__file__).resolve().parents[1] / '04_Python'
MENTOR = PYTHON_DIR / 'W06_crane.py'
STARTER = PYTHON_DIR / 'W06_crane_starter.py'

RECIPE = '''# STUDENT RECIPE: Write the drive, black-line decision and drop here.
async def student_delivery(lift_state, payout):
    # TODO 1: Await seek_marker(lift_state) and save the returned stop reason.
    # TODO 2: Decide if the returned reason confirms a black-line stop.
    # TODO 3: Only after confirmation, await lower_after_raise(lift_state, payout).
    print("Complete student_delivery before running the delivery.")


'''


def starter_text(mentor):
    _, first_line_end, body = mentor.partition('\n')
    settings, recipe_heading, rest = body.partition('# STUDENT RECIPE:')
    _, support_heading, support = rest.partition('# MENTOR SETTINGS:')
    if not (first_line_end and recipe_heading and support_heading):
        raise ValueError('Expected one student recipe above the mentor settings')

    # The student challenge starts with the load already at carrying height.
    settings, replacements = re.subn(
        r'^LIFT_MM = .+$',
        'LIFT_MM = 0  # Start with the platform already at carrying height.',
        settings,
        count=1,
        flags=re.MULTILINE,
    )
    if replacements != 1:
        raise ValueError('Could not find the LIFT_MM setting')
    header = ('# MechaRAMS YMCA | Week 6 student starter | SPIKE App 3 Python\n'
              '# Generated from W06_crane.py. Edit your own copy in the SPIKE App.\n')
    return header + settings + RECIPE + support_heading + support


if __name__ == '__main__':
    STARTER.write_text(starter_text(MENTOR.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')
