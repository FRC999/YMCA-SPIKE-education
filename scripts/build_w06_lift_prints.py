"""Build the Week 6 gear-lift field, worksheets and classroom packet."""

from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.pdfgen.canvas import Canvas

from build_w04_w05_mission_prints import INK, LINE, MUTED, TEAL, area, footer, heading, para, stroke, text
from build_w04_w05_print_packets import PREP, PRINTS, Section, build_packet
from build_w05_full_size_field import (
    BOTTOM, LEFT, PAGE, START, TILE_LENGTH, TILES, cut_lines, lane_sign, ruler, side_title,
)

FIELD = PRINTS / 'W06_Lift_Full_Size_Field.pdf'
ASSEMBLY = PREP / 'W06_Geared_Lift_Instructions.pdf'
CHECKLIST = PREP / 'W06_lift_Checklist.pdf'
TEAM = PRINTS / 'W06_lift_Team_Sheet.pdf'
BUILD = PRINTS / 'W06_lift_Build_Card.pdf'
TRAVEL_CM = 25


def field():
    c = Canvas(str(FIELD), pagesize=PAGE, invariant=1)
    c.setTitle('Week 6 Lift Lane - Full Size')
    text(c, 36, 574, 'MECHARAMS / CHESHIRE YMCA / WEEK 6', 9, TEAL, True)
    text(c, 36, 536, 'Assemble the lift lane', 28, bold=True)
    for y, title, body in (
        (471, '1  Print three tiles per robot', 'Print A, B and C in landscape at Actual Size on US Letter. Check the 5 cm ruler.'),
        (385, '2  Align and tape A to B to C', 'Cut along the dashed sides and straight between the two end marks. Butt the cut edges together, match the paired ticks and tape the back. Tape the lane flat.'),
        (289, '3  Mark the same chassis point', 'Align a fixed chassis reference between the START ticks. The FINISH ticks are 25 cm from START. Calibrate the wheel angle to that distance. Leave the lane and floor past tile C clear.'),
        (190, '4  Set the lift to its low mark', 'Place the foam cube on the tray. Put a second mark 8 mm above the low mark beside the guide. Score the lift height at the end of the controlled drive and record if the cube stayed aboard.'),
    ):
        text(c, 36, y, title, 14, TEAL, True)
        para(c, 36, y - 22, body, 625, 12, 17)
    ruler(c, 36, 52)
    c.showPage()
    for index, tile in enumerate(TILES):
        side_title(c, f'WEEK 6 / TILE {tile} / {("START", "FINISH", "RUNOUT")[index]}', 33, PAGE[1] / 2)
        side_title(c, 'TRAVEL UP TOWARD C / CUT ON DASHED EDGE MARKS', PAGE[0] - 31, PAGE[1] / 2)
        if index == 0:
            lane_sign(c, START, 'START', 'Align fixed chassis mark')
        elif index == 1:
            lane_sign(c, START + TRAVEL_CM - TILE_LENGTH, 'FINISH / 25 CM', 'Use the same chassis mark')
        else:
            text(c, LEFT + cm, BOTTOM + 17 * cm, 'RUNOUT / KEEP CLEAR', 10, TEAL, True)
        cut_lines(c, index)
        c.showPage()
    c.save()


def checklist():
    c = Canvas(str(CHECKLIST), pagesize=letter, invariant=1)
    heading(c, 6, 'Set up the gear-lift challenge', 'Mentor checklist / two robots and four teams')
    y = 663
    for title, items in (
        ('Print and prepare', (
            'Print the class packet once on US Letter at Actual Size, single-sided.',
            'Tape both A-B-C lanes. Prepare two removable lifts, two practice stands, two foam cubes, cord, spare axle bushes and rulers.',
        )),
        ('Rehearse separately on both robots', (
            'Confirm A left, B right and the lift port. Support the tray before any swap or reset.',
            'Check both gears by hand. Test the 15-degree jog from low and record the winding direction.',
            'Measure drum travel per turn. Verify low and 8 mm marks, then set a safe angle limit for each gear.',
            'Test lift-only and drive-only. Calibrate the 25 cm drive from the fixed chassis mark.',
            'Rehearse together with a light cube, then verify stop, hold and supported reset.',
        )),
        ('Record each kit before class', (
            'Kit A  Port ____  UP_SIGN ____  Drum ____ mm/turn  20T limit ____  36T limit ____  Wheels ____',
            'Kit B  Port ____  UP_SIGN ____  Drum ____ mm/turn  20T limit ____  36T limit ____  Wheels ____',
        )),
    ):
        text(c, 36, y, title, 13, TEAL, True)
        y -= 23
        for item in items:
            stroke(c, MUTED, 0.8)
            c.rect(36, y - 1, 8, 8, fill=0)
            y = para(c, 54, y, item, 522, 10.4, 15) - 8
        y -= 12
    para(c, 36, y, 'Open W06_lift.py and the Week 6 deck on the classroom computers. Leave the team '
         'projects in predict mode until a mentor approves powered tests.', 540, 10.4, 14)
    footer(c, 'WEEK 6 / MENTOR CHECKLIST')
    c.save()


def team_sheet():
    c = Canvas(str(TEAM), pagesize=letter, invariant=1)
    heading(c, 6, 'Calculate, lift, measure', 'Team ______   Kit ______   Names __________________________')
    text(c, 36, 656, '1  Work it out by hand', 13, TEAL, True)
    para(c, 36, 632, 'Sample: One drum turn winds 60 mm of cord. For an 8 mm rise, the drum turns '
         '8 / 60 of a turn, or 48 degrees. Multiply by driven teeth / 12 to get motor degrees.', 540, 11, 15)
    area(c, 36, 509, 540, 79)
    for x, label in ((49, 'Target'), (146, 'Driven gear'), (286, 'Motor degrees by hand'), (456, 'Python prints')):
        text(c, x, 567, label, 10, TEAL, True)
    for y, gear in ((544, '20 teeth'), (522, '36 teeth')):
        text(c, 49, y, '8 mm', 11)
        text(c, 146, y, gear, 11)
        text(c, 286, y, '____________', 11)
        text(c, 456, y, '__________', 11)
    text(c, 36, 480, '2  Use your kit measurement', 13, TEAL, True)
    para(c, 36, 454, 'Kit drum travel ____ mm per turn. Predict both angles at the same target. '
         'Measure your gear’s rise and share the paired result with the other team on the same kit.', 540, 11, 15)
    area(c, 36, 329, 540, 83)
    for x, label in ((49, 'Gear'), (121, 'Commanded angle'), (290, 'Measured rise'), (439, 'Error (actual - 8)')):
        text(c, x, 390, label, 10, TEAL, True)
    for y, gear in ((365, '20T'), (342, '36T')):
        text(c, 49, y, gear, 11)
        text(c, 121, y, '________ degrees', 11)
        text(c, 290, y, '________ mm', 11)
        text(c, 439, y, '________ mm', 11)
    text(c, 36, 294, '3  Drive forward and lift', 13, TEAL, True)
    para(c, 36, 270, 'Chosen gear ____  At finish: rise ____ mm  Cube aboard? ____  Both motions overlapped? ____',
         540, 11, 15)
    para(c, 36, 230, 'Why did the gear swap change the motor angle for the same lift height?', 540, 11, 15)
    stroke(c, LINE)
    c.lines([(36, 194, 576, 194), (36, 165, 576, 165)])
    footer(c, 'WEEK 6 / TEAM SHEET')
    c.save()


def main():
    field()
    checklist()
    team_sheet()
    writer = PdfWriter()
    writer.add_page(PdfReader(ASSEMBLY).pages[5])
    writer.write(BUILD)
    plan = (
        Section('Mentor checklist', CHECKLIST),
        Section('Lane assembly and Kit A tiles', FIELD, 1, 4),
        Section('Kit B lane tiles', FIELD, 2, 4),
        Section('Mentor lift build', ASSEMBLY, 1, 5),
        Section('Team sheets (4 + spare)', TEAM, copies=5),
        Section('Student gear-swap cards', BUILD, copies=4),
        Section('Attendance', PRINTS / 'Attendance.pdf'),
    )
    build_packet(6, 'W06_Class_Print_Packet.pdf', 'Week 6 Gear Lift Class Print Packet', plan=plan)


if __name__ == '__main__':
    main()
