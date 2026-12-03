"""Generate the Week 6 lift prototype and timed gear-swap instructions."""

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen.canvas import Canvas

from build_w04_w05_mission_prints import (
    INK, LINE, MUTED, ORANGE, PALE, ROOT, TEAL, area, circle, footer, heading, para, stroke, text,
)

OUTPUT = ROOT / '01_Instructor/Class_Preparation/W06_Geared_Lift_Instructions.pdf'
BASE = ('https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt06873e1b438a0d7e/'
        '5ec8e66f033ad5045f4c79a6/driving-base-bi-pdf-book1of1.pdf?locale=en-us#page=30')
INVENTORY = ('https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt28cad37f1f002fd3/'
             '5f8801b982eaa522ca601c89/le_spike_prime_element_overview.pdf?locale=fr-fr#page=2')
GEARS = 'https://education.lego.com/en-us/lessons/advancing-with-spm/gear/'

# Both the original motor and the drum turn around vertical axles.
DRIVER = 12
OPTIONS = ((20, 2), (36, 3))


def link(canvas, x, y, title, url):
    text(canvas, x, y, title, 9.5, TEAL)
    width = canvas.stringWidth(title, 'Helvetica', 9.5)
    canvas.linkURL(url, (x, y - 2, x + width, y + 10), relative=0)


def step(canvas, y, title, body, width=540):
    text(canvas, 36, y, title, 12, TEAL, True)
    return para(canvas, 36, y - 17, body, width, 10.5, 14) - 10


def gear_view(canvas, x, y, teeth, intervals):
    """Top view with pitch circles on a nominal Technic hole grid."""
    unit = 19
    output_x = x + intervals * unit
    circle(canvas, x, y, DRIVER * unit / 16, INK, fill='#FFFFFF')
    circle(canvas, output_x, y, teeth * unit / 16, TEAL, fill='#D9EEE8')
    for position in range(4):
        stroke(canvas, MUTED, 0.8)
        canvas.circle(x + position * unit, y, 2.8, stroke=1, fill=0)
    text(canvas, x - 1, y + 25, '12T input', 9, INK, True, True)
    text(canvas, output_x, y + teeth * unit / 16 + 8, f'{teeth}T', 10, TEAL, True, True)
    text(canvas, x + 36, y - 59, f'{intervals} hole intervals', 9, MUTED, centered=True)


def lift_view(canvas):
    """Side view of the centered cord path, guide and load."""
    area(canvas, 326, 338, 250, 158)
    text(canvas, 339, 478, 'Side view / cord path', 10, TEAL, True)
    stroke(canvas, INK, 1.5)
    canvas.lines([(345, 363, 520, 363), (520, 363, 520, 438), (484, 363, 484, 431)])
    area(canvas, 348, 377, 32, 17, '#C5D1D7')
    stroke(canvas, INK, 1.2)
    canvas.lines([(374, 394, 374, 410), (409, 372, 409, 427)])
    area(canvas, 360, 398, 27, 8, '#9EADB4')
    area(canvas, 387, 398, 44, 8, '#91BCB4')
    area(canvas, 400, 412, 18, 13, '#C5D1D7')
    circle(canvas, 507, 426, 8, TEAL, fill='#FFFFFF')
    stroke(canvas, ORANGE, 1.6)
    canvas.lines([(409, 425, 507, 434), (515, 426, 515, 390)])
    canvas.line(497, 390, 555, 390)
    canvas.setFillColor(HexColor(ORANGE))
    canvas.rect(527, 392, 16, 16, stroke=0, fill=1)
    text(canvas, 396, 438, 'Drum', 8.5, INK, True)
    text(canvas, 453, 453, 'Guide pulley', 8.5, INK, True)
    text(canvas, 535, 374, 'Tray', 8.5, INK, True)
    text(canvas, 343, 349, 'The gears sit below the drum on vertical axles.', 8.5, MUTED)


def mentor_build(canvas):
    heading(canvas, 6, 'Prebuild the removable lift', 'Mentor prototype / SPIKE Prime Practice Driving Base')
    canvas.saveState()
    canvas.translate(0, 160)
    area(canvas, 36, 338, 278, 158)
    text(canvas, 49, 478, 'Top view / fit one of these pairs', 10, TEAL, True)
    gear_view(canvas, 69, 421, *OPTIONS[0])
    gear_view(canvas, 187, 421, *OPTIONS[1])
    lift_view(canvas)
    canvas.restoreState()

    y = step(canvas, 475, '1  Locate the existing drive gear',
             'Steps 28 and 32 show the exposed gear on the front attachment motor. Leave that gear on its '
             'vertical axle. Count its teeth before using this layout. It is drawn here as 12T.')
    y = step(canvas, y, '2  Pin on a rigid bridge',
             'Build one bridge and lift per robot. Use two stiff Technic supports, cross-bracing and friction '
             'pins to attach across both front rails. Match the pin holes to your base. Leave room for the hub '
             'cables, wheels and the largest gear.')
    y = step(canvas, y, '3  Prepare two axle positions',
             'Use the motor gear center as zero. Mark holes two and three intervals forward on the same '
             'centerline. Stack two round-hole supports with both positions aligned vertically. Space the '
             'supports so the axle cannot tip. Use bushes to hold the driven gear level with the motor gear.')

    y = step(canvas, y, '4  Fit one drum and one guided tray',
             'Use a small axle-locking pulley as the drum above the gear. Run a single layer of '
             'short cord to a fixed guide pulley and down to the middle of the tray. Keep the tray level with '
             'two guide rails. With the tray at its bottom rest, remove slack again after each axle move.')
    y = step(canvas, y, '5  Set up the swaps before students arrive',
             'Use an axle-locking 20T and 36T double-bevel gear per robot. Label the axle positions 20 and 36. '
             'Make the gear and drum axle easy to pull out with the tray supported at its bottom rest. '
             'Check smooth meshing and bushing clearance in both positions.')
    y = step(canvas, y, 'Pack for both stations',
             'For each robot, pack one lift, both driven gears, spare bushes and a lightweight cube. Build '
             'a practice stand with the same front pin spacing and a hand-cranked 12T input. Clip the same '
             'lift onto the stand for gear swaps. Print pages 1-2 for mentors and page 3 per team, plus a spare.')
    assert y >= 88
    link(canvas, 36, 74, 'LEGO base steps 28 and 32', BASE)
    link(canvas, 243, 74, 'LEGO SPIKE Prime parts overview', INVENTORY)
    footer(canvas, 'WEEK 6 / MENTOR BUILD / 1 OF 3')


def mentor_test(canvas):
    heading(canvas, 6, 'Rehearse both gear ratios', 'Mentor setup / verify fit and motor travel on each robot')
    area(canvas, 36, 523, 540, 133)
    text(canvas, 51, 636, 'Driven gear', 11, TEAL, True)
    text(canvas, 178, 636, 'Motor : drum turns', 11, TEAL, True)
    text(canvas, 359, 636, 'Drum turns for 15 motor turns', 10.5, TEAL, True)
    for y, teeth, ratio, turns in ((608, 20, '5 : 3', 9), (582, 36, '3 : 1', 5)):
        text(canvas, 51, y, f'{teeth} teeth', 11, INK, True)
        text(canvas, 178, y, ratio, 11)
        text(canvas, 359, y, str(turns), 11)
    para(canvas, 51, 552, 'These turns explain the ratio on paper. Use the rehearsed short movement on the '
         'robot. At the same motor speed, the 36T gear turns more slowly and can exert more turning force.', 510, 9.6, 12)

    y = step(canvas, 503, '1  Test the gears with the wheels stopped',
             'Leave the wheel motors in A and B. Trace the front motor cable and connect it to a checked free '
             'port. Start with the empty tray at its bottom rest. Make a short, low-speed lift move and confirm '
             'the direction. Repeat with the same motor angle and speed for both gears. Before a swap on '
             'the robot, the mentor switches off power and supports the tray; the student refits the axle.')
    y = step(canvas, y, '2  Mark the lift height and check the stop',
             'Mark a low, visible target below the top of the guide. Increase motor travel in small steps '
             'while rehearsing, then record a safe command for each gear. Keep the cord and tray clear of '
             'wheels and gears. If the gear skips, the guide binds or the tray sinks after stopping, fix the '
             'fit or hold before testing with cargo.')
    y = step(canvas, y, '3  Add a short drive with a loaded tray',
             'Try one lightweight cube. In the mentor-tested project, start the bounded forward move and '
             'bounded lift move together. Observe both endpoints and confirm Stop and the reset routine. '
             'Use the same short route and same start height for the two ratios. Let students try concurrent '
             'motion only after both gear setups pass separately and the chosen loaded run passes.')
    y = step(canvas, y, 'Connect the calculation to the program',
             'Predict drum degrees = motor degrees x 12 / driven teeth. To move the drum a chosen angle, '
             'compute motor degrees = drum degrees x driven teeth / 12. Students select the tested gear '
             'setting and check whether the tray reaches the target before the wheels stop.')
    y = step(canvas, y, 'Run the station swap',
             'Start with the lifts on the practice stands. While build teams compare gears, programming '
             'teams can test the forward route with the lift motor disconnected. Once both groups have had '
             'a build turn, pin each lift back on its robot for the combined tests.')
    y = para(canvas, 36, y, 'Record per kit: lift port ____   Shared test angle ____   20T lift angle ____   '
             '36T lift angle ____   Loaded run passed ____', size=9.7, leading=13)
    assert y >= 72
    link(canvas, 36, 65, 'LEGO Education gear-ratio reference', GEARS)
    footer(canvas, 'WEEK 6 / MENTOR REHEARSAL / 2 OF 3')


def student_card(canvas):
    heading(canvas, 6, 'Swap a gear and test the lift', '15-minute build station / Team __________   Kit __________')
    y = step(canvas, 650, '0-3 min   Count and predict',
             'Find the 12-tooth motor gear. Point to the two marked axle positions. Which driven gear do you '
             'think will raise the tray farther for the same motor turn? Write your prediction.')
    y = para(canvas, 36, y, 'Our prediction ___________________________________________________________', size=10.5)
    y = step(canvas, y - 14, '3-7 min   Fit the 20-tooth gear',
             'On the practice stand, support the tray at the bottom. Slide the 20T gear onto the '
             'drum axle. Put the axle in the hole marked 20 and reattach its bushes. Ask the mentor to check '
             'the gear teeth line up and the cord stays clear. Turn the stand crank one full turn by hand.')
    y = step(canvas, y, '7-11 min   Try the 36-tooth gear',
             'Support the tray, remove the axle and change the driven gear. Move the axle to hole 36. Keep '
             'the 12T input and the same drum. Replace the bushes and reset the tray. Turn the crank one '
             'full turn again.')
    y = step(canvas, y, '11-15 min   Choose and explain',
             'Choose the gear you would test on the robot. Which gear raised the tray farther? Which would '
             'you try for a heavier cube, and why? Mark your chosen gear and ask the mentor to check your fit.')

    table_top = y - 4
    area(canvas, 36, table_top - 77, 540, 77)
    for x, title in ((50, 'Driven gear'), (172, 'Your prediction'), (357, 'What did the tray do?')):
        text(canvas, x, table_top - 19, title, 10.5, TEAL, True)
    stroke(canvas, LINE, 0.7)
    for label, row in (('20T', table_top - 43), ('36T', table_top - 66)):
        text(canvas, 50, row, label, 11, bold=True)
        canvas.line(169, row - 4, 337, row - 4)
        canvas.line(355, row - 4, 548, row - 4)

    y = step(canvas, table_top - 107, 'At the robot station   Drive forward while lifting',
             'Start both trials from the same tray height. Ask the mentor to use the same short lift command '
             'to compare the gears. For the final run, use your chosen gear and its approved setting. '
             'Success means the tray reaches the height mark by the finish and the cube stays aboard.')
    y = para(canvas, 36, y, 'Chosen gear ____    Lift reached the mark? ____    Cube stayed aboard? ____', size=10.5)
    assert y >= 66
    footer(canvas, 'WEEK 6 / STUDENT BUILD CARD / 3 OF 3')


def main():
    canvas = Canvas(str(OUTPUT), pagesize=letter, invariant=1)
    canvas.setTitle('Week 6 Geared Lift Instructions')
    canvas.setAuthor('MechaRAMS / Cheshire YMCA')
    mentor_build(canvas)
    mentor_test(canvas)
    student_card(canvas)
    canvas.save()


if __name__ == '__main__':
    main()
