"""Build the classroom crane's lane, checklist, worksheets and class packet."""

from io import BytesIO

from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen.canvas import Canvas

from build_w04_w05_mission_prints import LINE, MUTED, TEAL, area, footer, heading, para, stroke, text
from build_w04_w05_print_packets import PREP, PRINTS, Section, build_packet
from build_w05_full_size_field import PAGE, ruler


FIELD = PRINTS / 'W06_Lift_Full_Size_Field.pdf'
MARKER_FIELD = PRINTS / 'W05_Delivery_Strip_Full_Size_Field.pdf'
CHECKLIST = PREP / 'W06_lift_Checklist.pdf'
TEAM = PRINTS / 'W06_lift_Team_Sheet.pdf'
BUILD = PRINTS / 'W06_lift_Build_Card.pdf'


def field():
    stream = BytesIO()
    c = Canvas(stream, pagesize=PAGE, invariant=1)
    text(c, 36, 574, 'MECHARAMS / CHESHIRE YMCA / WEEK 6', 9, TEAL, True)
    text(c, 36, 536, 'Set up the crane delivery lane', 28, bold=True)
    text(c, 36, 508, 'Reuse the 24 × 60 cm Week 5 lane and its movable dark strip.', 13, MUTED)
    for y, title, body in (
        (465, '1  Print and join the lane', 'Print pages 2–5 in landscape at 100% or Actual Size. Check the 5 cm ruler. Cut the three tiles on the side dashes and straight between the marked ends. Match the seam ticks and tape A, B and C together from behind.'),
        (358, '2  Place the strip and set the start', 'Cut out the strip. Begin with its near edge at the 25 cm marks on B. Tape its ends to keep it flat. Center the downward sensor between the START marks on A. Face C and leave the floor past C clear.'),
        (250, '3  Locate the bay during an empty rehearsal', 'At the marker stop, mark the floor under the suspended platform. Lower it and check its actual landing point. Mark the bay beside the platform’s exit edge. Keep the bay markers clear of the wheels and sensor.'),
        (139, '4  Run once with the strip removed', 'Confirm the robot stops within the clear runout and the winch does not lower. Restore the strip. Rehearse a stop and touchdown before adding the cube.'),
    ):
        text(c, 36, y, title, 14, TEAL, True)
        para(c, 36, y - 22, body, 680, 12, 17)
    ruler(c, 36, 43)
    c.save()
    stream.seek(0)
    writer = PdfWriter()
    writer.add_metadata({'/Title': 'Week 6 Crane Delivery Lane', '/Author': 'MechaRAMS / Cheshire YMCA'})
    writer.add_page(PdfReader(stream).pages[0])
    for page in PdfReader(MARKER_FIELD).pages[1:]:
        writer.add_page(page)
    writer.write(FIELD)


def checklist():
    c = Canvas(str(CHECKLIST), pagesize=letter, invariant=1)
    heading(c, 6, 'Set up the classroom crane', 'Mentor checklist / four teams and two lanes')
    y = 644
    for title, items in (
        ('Print and prepare', (
            'Print one class packet on US Letter at Actual Size, single-sided with automatic orientation.',
            'Make both lanes using each set of A, B and C tiles and a strip. Lay out four platform blanks, foam cubes, spare LEGO pieces and rulers.',
        )),
        ('Rehearse on each available crane', (
            'Confirm A left wheel, B right wheel, E large winch motor and F color sensor. Check the 12T/36T mesh, thread path and the boom mounts.',
            'Confirm -1 winds in/up and +1 pays out/down. The bench lift was stable at 800 motor degrees per second. Drive is set to 120 wheel degrees per second.',
            'Mark a low start with taut thread and the platform clear of the floor. Verify winding rate and raise and payout limits with an empty platform.',
            'Check light/dark readings, a confirmed stop on the strip and a bounded stop with it removed. The platform must stay up on a miss.',
            'Run deliver empty first. Place the bay at the actual landing point on the exit side. Test with the foam cube, then rehearse the supported reset.',
        )),
    ):
        text(c, 36, y, title, 13, TEAL, True)
        y -= 22
        for item in items:
            stroke(c, MUTED, 0.8)
            c.rect(36, y - 1, 8, 8, fill=0)
            y = para(c, 54, y, item, 522, 10.4, 15) - 8
        y -= 10
    text(c, 36, y, 'Kit settings', 13, TEAL, True)
    for kit in ('A', 'B'):
        y -= 21
        text(c, 36, y, f'{kit}   Thread ____ mm/turn    Threshold ____    Steps ____    Raise limit ____    Payout limit ____    Extra ____', 9.3)
    y = para(c, 36, y - 24, 'Open W06_crane.py in predict mode. With one powered crane, share it and use the second lane for a hand-lowering trial.', 540, 10.4, 14)
    assert y > 158, y
    footer(c, 'WEEK 6 / MENTOR CHECKLIST')
    c.save()


def team_sheet():
    c = Canvas(str(TEAM), pagesize=letter, invariant=1)
    heading(c, 6, 'Predict, lift and unload', 'Team ______   Kit ______   Names __________________________')
    text(c, 36, 653, '1  Work out the angle by hand', 13, TEAL, True)
    para(c, 36, 630, 'The 12T motor gear drives the 36T gear. The 5.6 mm barrel winds about 17.6 mm of thread per turn. Use the pi key on your calculator and round at the end.', 540, 11, 15)
    area(c, 36, 520, 540, 69)
    text(c, 49, 565, 'Motor turns per drum turn = 36 ÷ 12 = ______', 11, TEAL, True)
    text(c, 49, 540, 'Motor degrees for 8 mm = round(8 ÷ (pi × 5.6) × 3 × 360) = ______', 11)
    text(c, 36, 488, '2  Check what the Python function returns', 13, TEAL, True)
    para(c, 36, 464, 'Run predict at 8 mm and 4 mm. If your mentor has measured the winding rate, use it for a second prediction. Keep the same low start for a powered test.', 540, 11, 15)
    text(c, 36, 411, 'Measured winding rate ______ mm per drum turn', 11)
    area(c, 36, 303, 540, 85)
    for x, title in ((49, 'Target'), (137, 'Motor degrees by hand'), (309, 'Python prints'), (454, 'Measured rise')):
        text(c, x, 366, title, 9.7, TEAL, True)
    for y, height in ((342, 8), (319, 4)):
        text(c, 49, y, f'{height} mm')
        text(c, 137, y, '__________')
        text(c, 309, y, '__________')
        text(c, 454, y, '________ mm')
    text(c, 36, 268, '3  Observe the combined run', 13, TEAL, True)
    text(c, 36, 243, 'Cube stayed aboard? ______   Stopped on strip? ______   Unloaded in bay? ______')
    para(c, 36, 201, 'What does return give back to the program? What part of your design made the cube leave?', 540)
    stroke(c, LINE)
    c.lines([(36, 166, 576, 166), (36, 136, 576, 136)])
    footer(c, 'WEEK 6 / TEAM SHEET')
    c.save()


def build_card():
    c = Canvas(str(BUILD), pagesize=letter, invariant=1)
    heading(c, 6, 'Unload on touchdown', 'Build station / 15 minutes')
    para(c, 36, 649, 'Keep one foam cube aboard while the platform lifts and moves. When the platform touches the floor, your build should let the cube leave into the bay.', 540, 11, 15)
    text(c, 36, 595, '0–4 min   Sketch two different ways before building', 13, TEAL, True)
    para(c, 36, 572, 'For each idea, mark what holds the cube, what touches the floor first and where the cube exits.', 540, 11, 15)
    stroke(c, LINE)
    for x, name in ((36, 'Idea 1'), (312, 'Idea 2')):
        c.roundRect(x, 323, 264, 209, 5, stroke=1, fill=0)
        text(c, x + 12, 510, name, 11, TEAL, True)
    text(c, 36, 290, '4–9 min   Choose one idea and build it on the platform blank', 13, TEAL, True)
    text(c, 36, 261, 'We picked idea ____ because __________________________________________________')
    text(c, 36, 218, '9–13 min   Hand-lower the platform twice', 13, TEAL, True)
    text(c, 36, 193, 'Test 1 ________________________    Test 2 ________________________')
    text(c, 36, 163, 'One thing we changed _________________________________________________________')
    text(c, 36, 118, '13–15 min   Show the mentor how it unloads and resets', 13, TEAL, True)
    para(c, 36, 94, 'Use the chosen build for the combined run after both teams finish their station turns.', 540, 10.5, 14)
    footer(c, 'WEEK 6 / TOUCHDOWN BUILD CARD')
    c.save()


def main():
    field()
    checklist()
    team_sheet()
    build_card()
    plan = (
        Section('Mentor checklist', CHECKLIST),
        Section('Crane lane setup', FIELD),
        Section('Kit A lane tiles and strip', FIELD, 2, 5),
        Section('Kit B lane tiles and strip', FIELD, 2, 5),
        Section('Team sheets (4 + spare)', TEAM, copies=5),
        Section('Touchdown build cards', BUILD, copies=4),
        Section('Attendance', PRINTS / 'Attendance.pdf'),
    )
    build_packet(6, 'W06_Class_Print_Packet.pdf', 'Week 6 Classroom Crane Print Packet', plan=plan)


if __name__ == '__main__':
    main()
