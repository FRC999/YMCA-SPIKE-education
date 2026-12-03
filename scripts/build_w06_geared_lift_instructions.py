"""Generate the Week 6 lift prototype and timed gear-swap instructions."""

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen.canvas import Canvas

from build_w04_w05_mission_prints import (
    INK, LINE, MUTED, ORANGE, ROOT, TEAL, area, circle, footer, heading, para, stroke, text,
)

OUTPUT = ROOT / '01_Instructor/Class_Preparation/W06_Geared_Lift_Instructions.pdf'
BASE = ('https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt06873e1b438a0d7e/'
        '5ec8e66f033ad5045f4c79a6/driving-base-bi-pdf-book1of1.pdf?locale=en-us#page=36')
INVENTORY = ('https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt28cad37f1f002fd3/'
             '5f8801b982eaa522ca601c89/le_spike_prime_element_overview.pdf?locale=en-us#page=1')
GEARS = 'https://education.lego.com/en-us/lessons/advancing-with-spm/gear/'

# Stations are 8 mm apart, forward from the motor axle. Lateral holes are
# counted from the left when looking from the rear of the robot.
PARTS = (
    ('Straight 15L Technic beam', 2, 'Pin-on rails'),
    ('Straight 13L Technic beam', 4, 'Two guide crossbars and two stand crossbars'),
    ('Straight 11L Technic beam', 4, 'Upper and lower axle bearings'),
    ('Straight 9L Technic beam', 2, 'Stand side rails'),
    ('Straight 5L Technic beam', 4, 'Tray slider, two runners and tie bar'),
    ('Straight 3L Technic beam', 2, 'Spacers between the bearing decks'),
    ('Axle/pin/axle cross block, 3L (32184 family)', 2, 'Pulley supports with round middle holes'),
    ('2L friction pin / 3L friction pin', '18 / 4', 'Frame, tray and stand joints'),
    ('Pin with cross axle end', 2, 'Mount the two pulley supports'),
    ('11L / 8L / 5L / 4L Technic cross axle', '2 / 1 / 1 / 1', 'Guides / drum / guide pulley / crank'),
    ('Full Technic axle bush (3713)', 14, '3 drum, 8 guides, 2 pulley, 1 stand'),
    ('2L cross-axle joiner', 1, 'Hand crank knob'),
    ('12T / 20T / 36T double-bevel gear', '1 each', '12T spare for stand, 20T and 36T for lift'),
    ('24 mm wedge-belt wheel (4185 / 49750)', 2, 'Bare wheels, one drum and one pulley'),
)


def link(canvas, x, y, title, url):
    text(canvas, x, y, title, 9.5, TEAL)
    width = canvas.stringWidth(title, 'Helvetica', 9.5)
    canvas.linkURL(url, (x, y - 2, x + width, y + 10), relative=0)


def step(canvas, y, title, body, width=540):
    text(canvas, 36, y, title, 12, TEAL, True)
    return para(canvas, 36, y - 17, body, width, 10.5, 14) - 10


def arrow(canvas, x, y, dx, dy):
    stroke(canvas, TEAL, 1.6)
    canvas.lines([(x, y, x + dx, y), (x + dx - 5, y + 4, x + dx, y),
                  (x + dx, y, x + dx - 5, y - 4)] if dx else
                 [(x, y, x, y + dy), (x - 4, y + dy - 5, x, y + dy),
                  (x, y + dy, x + 4, y + dy - 5)])


def side_view(canvas):
    """Show the cord, vertical tray travel and horizontal drive direction."""
    area(canvas, 36, 528, 540, 138)
    text(canvas, 51, 645, 'Side view', 11, TEAL, True)
    stroke(canvas, INK, 1.4)
    canvas.lines([(85, 555, 505, 555), (390, 555, 390, 628)])
    area(canvas, 122, 560, 63, 18, '#C5D1D7')
    area(canvas, 249, 570, 40, 7, '#91BCB4')
    area(canvas, 162, 570, 87, 7, '#9EADB4')
    stroke(canvas, INK, 1.1)
    canvas.lines([(168, 568, 168, 581), (270, 565, 270, 605)])
    area(canvas, 260, 591, 20, 6, '#C5D1D7')
    text(canvas, 249, 609, 'Drum', 9, INK, True)
    circle(canvas, 408, 633, 10, TEAL, fill='#FFFFFF')
    text(canvas, 428, 638, 'Guide pulley', 9, INK, True)
    stroke(canvas, ORANGE, 1.5)
    canvas.lines([(268, 596, 403, 642), (418, 633, 418, 573), (399, 573, 470, 573)])
    canvas.setFillColor(HexColor(ORANGE))
    canvas.rect(422, 574, 14, 14, stroke=0, fill=1)
    canvas.saveState()
    stroke(canvas, TEAL, 1.2)
    canvas.setDash(3, 2)
    canvas.line(399, 606, 470, 606)
    canvas.rect(422, 607, 14, 14, stroke=1, fill=0)
    canvas.restoreState()
    arrow(canvas, 452, 577, 0, 25)
    text(canvas, 477, 602, 'Lift target', 9, TEAL, True)
    text(canvas, 477, 570, 'Start low', 9, INK, True)
    text(canvas, 87, 537, 'Robot drives forward', 9, TEAL, True)
    arrow(canvas, 183, 540, 42, 0)


def parts_page(canvas):
    heading(canvas, 6, 'Gather parts for one lift', 'Mentor prototype / LEGO SPIKE Prime Practice Driving Base')
    side_view(canvas)
    text(canvas, 36, 509, 'LEGO part', 10, TEAL, True)
    text(canvas, 297, 509, 'Count', 10, TEAL, True)
    text(canvas, 354, 509, 'Where it goes', 10, TEAL, True)
    for row, (name, count, use) in enumerate(PARTS):
        y = 492 - 17 * row
        if row % 2 == 0:
            area(canvas, 36, y - 5, 540, 15)
        text(canvas, 43, y, name, 9.5)
        text(canvas, 297, y, str(count), 9.5)
        text(canvas, 354, y, use, 9.3)

    y = step(canvas, 243, 'Bring the non-LEGO parts',
             'Per setup, bring 35 cm of thin non-stretch cord, 56 x 56 mm cardstock, tape, a ruler, a '
             '20-25 mm foam cube, a stiff 220 x 140 mm stand backing and two 55 x 20 x 28 mm risers. '
             'The core kit lists the pulley wheels. Supply the cord separately.')
    y = step(canvas, y, 'Count for two robots and print',
             'Double the list. Keep the installed 12T on each robot. The kit lists 10 full bushes, so '
             'budget at least four extra per setup plus any already in use. Print pages 1-5 for mentors '
             'and page 6 per team plus a spare. Bench-fit the prototype on both physical robots before class.')
    assert y >= 77
    link(canvas, 36, 69, 'LEGO Practice Driving Base / completed model', BASE)
    link(canvas, 311, 69, 'LEGO 45678 core kit inventory', INVENTORY)
    footer(canvas, 'WEEK 6 / PARTS AND OVERVIEW / 1 OF 6')


def bridge_view(canvas):
    area(canvas, 36, 481, 540, 184)
    text(canvas, 49, 649, 'Top view / removable rails and crossbars', 10, TEAL, True)
    origin = 101
    unit = 28
    for rail_y in (622, 516):
        area(canvas, origin - unit - 11, rail_y - 6, 14 * unit + 22, 12, '#CBD7DB')
        for station in range(-1, 14):
            circle(canvas, origin + station * unit, rail_y, 2.7, INK, fill='#FFFFFF')
    for station in (2, 3, 8):
        x = origin + station * unit
        area(canvas, x - 8, 504, 16, 130, '#B9DBD4')
        for index in range(11):
            circle(canvas, x, 516 + index * 10.6, 2.4, TEAL, fill='#FFFFFF')
    for y in (505.4, 632.6):
        circle(canvas, origin + 8 * unit, y, 2.4, TEAL, fill='#FFFFFF')
    for station in (0, 1):
        for rail_y in (622, 516):
            circle(canvas, origin + station * unit, rail_y, 3.4, ORANGE, fill=ORANGE)
    circle(canvas, origin, 569, 9, INK, fill='#FFFFFF')
    text(canvas, origin, 566, '12', 8, INK, True, True)
    for station, label in ((-1, '-1'), (0, '0'), (1, '1'), (2, '2'), (3, '3'), (8, '8'), (13, '13')):
        text(canvas, origin + station * unit, 491, label, 9, INK, True, True)
    text(canvas, 214, 585, '11L bearings at 2 and 3', 9, INK)
    text(canvas, 349, 571, '13L guide at 8', 9, INK)
    text(canvas, 390, 647, 'Orange dots show the 4 mount pins.', 9, MUTED)
    arrow(canvas, 476, 569, 54, 0)
    text(canvas, 507, 551, 'Front', 9, TEAL, True, True)


def bridge_page(canvas):
    heading(canvas, 6, 'Build the pin-on gear frame', 'Mentor assembly / bridge, gear bearings and removable drum')
    bridge_view(canvas)
    y = step(canvas, 462, '1  Locate the four mount holes',
             'Face the robot forward with the black side rails running front to back. Count each chassis '
             'rail from its front tip. On the official base, hole 3 lines up with the center of the '
             '12T gear, and the two rails measure 80 mm center to center. Check those references on your '
             'base. Call the gear line station 0 and number toward the front in 8 mm steps.')
    y = step(canvas, y, '2  Fit the two 15L module rails',
             'Lay the 15L beams flat directly above the black rails with their rear ends at station -1 '
             '(chassis hole 4). Press four 2L pins through the two layers at stations 0 and 1 '
             '(module holes 2 and 3, over chassis holes 3 and 2). Keep the two mount holes at each side '
             'accessible. The rest of the lift stays on these beams when you move it to the stand.')
    y = step(canvas, y, '3  Make the two bearing decks',
             'Lay an 11L beam flat across both rails at station 2 and another at 3. Pin their end holes '
             'to the rails with four 2L pins. Place a flat 3L spacer front to back at holes 2 and 10 of '
             'the crossbars. Place the other two 11L beams directly above the first pair. Join each '
             'three-layer stack through the spacer with two 3L pins. Leave center hole 6 free in all four beams.')
    y = step(canvas, y, '4  Stack the 8L drum axle parts',
             'Slide the axle down through both center holes at station 2 for 20T, or station 3 for 36T. '
             'Below the bearings fit one full bush then the driven gear. Above the top beam fit one full '
             'bush, the drum wheel, then a retaining bush. Match the driven gear height to the 12T input '
             'and leave a little axial play. Both gears lie flat on vertical axles.')
    y = step(canvas, y, '5  Check both gear settings',
             'At 2 the centers are 16 mm apart. At 3 they are 24 mm apart. With power off and the tray '
             'supported, pull the top bush and drum off, hold the gear underneath and slide the axle up '
             'out of the decks. Fit the other gear in its marked station. Spin by hand and check the motor '
             'shell and bearings for rubbing before treating the fit as ready.')
    assert y >= 60
    footer(canvas, 'WEEK 6 / GEAR FRAME / 2 OF 6')


def guide_view(canvas):
    area(canvas, 36, 493, 540, 172)
    text(canvas, 51, 646, 'Front view / 32 mm guide spacing', 10, TEAL, True)
    text(canvas, 319, 646, 'Tray frame / from above', 10, TEAL, True)
    for x in (127, 181):
        stroke(canvas, INK, 2.1)
        canvas.line(x, 514, x, 626)
        for y in (522, 536, 605, 618):
            area(canvas, x - 5, y, 10, 4, '#81939A')
    for y in (528, 610):
        area(canvas, 65, y, 178, 7, '#B9DBD4')
    area(canvas, 121, 545, 66, 7, '#F1C0A1')
    arrow(canvas, 207, 553, 0, 35)
    text(canvas, 219, 577, 'Moves up', 9, TEAL, True)
    text(canvas, 211, 608, 'Top 13L', 9, INK)
    text(canvas, 211, 526, 'Bottom 13L', 9, INK)
    text(canvas, 52, 543, '5L slider', 9, INK)
    stroke(canvas, LINE, 1.0)
    canvas.line(298, 507, 298, 641)
    for x in (397, 435):
        area(canvas, x - 6, 510, 12, 104, '#B9DBD4')
    for y in (611, 567):
        area(canvas, 375, y - 6, 82, 12, '#F1C0A1')
    circle(canvas, 416, 567, 3.5, ORANGE, fill='#FFFFFF')
    text(canvas, 468, 608, 'F8  Slider', 9, INK)
    text(canvas, 468, 564, 'F10  Cord tie', 9, INK)
    text(canvas, 468, 524, '5L runners', 9, INK)
    text(canvas, 318, 519, 'Front', 9, TEAL, True)


def platform_page(canvas):
    heading(canvas, 6, 'Build the vertical tray guides', 'Mentor assembly / sliding platform and end stops')
    guide_view(canvas)
    y = step(canvas, 473, '6  Pin on the bottom guide crossbar',
             'At station 8, lay one 13L beam flat across the module rails. Pin holes 2 and 12 to the '
             'rails with two 2L pins. The middle is hole 7. Guide axles go through holes 5 and 9, '
             'four intervals apart.')
    y = step(canvas, y, '7  Make the moving tray frame',
             'Use a flat 5L beam, across the robot width, as the slider. Its end holes ride on the guide '
             'axles. Pin the rear holes of two flat 5L runners under slider holes 2 and 4, pointing forward. '
             'Put another flat 5L beam across the runners at their hole 3 (station 10). Pin that tie bar at '
             'holes 2 and 4. Its center hole is the cord attachment.')
    y = step(canvas, y, '8  Stack the guides and stops',
             'For each 11L guide axle, stack these parts from bottom to top. Full bush, bottom 13L beam, '
             'full bush for the low stop, slider end hole, full bush for the upper stop, top 13L beam, '
             'full bush. Use holes 5 and 9 in both 13L beams. Space the top and bottom beams 64 mm apart '
             'center to center. Seat the stop bushes against their beams. Check that the slider falls '
             'under its own weight.')
    y = step(canvas, y, '9  Fold a 40 x 40 mm tray with 8 mm lips',
             'Cut a 56 x 56 mm card square. Score 8 mm in from each edge and cut out the four corner '
             'squares. Fold the edges up and tape the corners. Tape the deck to the slider and tie bar, '
             'with the rear crease above the slider. Punch a small hole over the tie bar center, 16 mm '
             'forward of the rear crease, for the cord. Center the foam cube near that point.')
    y = step(canvas, y, '10  Mark the upward travel',
             'Place the tray at its low stops. Add a removable mark 8 mm higher beside one guide. Slide the '
             'tray up by hand to check that the cube clears the frame and that the guides stay parallel.')
    assert y >= 60
    footer(canvas, 'WEEK 6 / VERTICAL GUIDES AND TRAY / 3 OF 6')


def pulley_and_stand_page(canvas):
    heading(canvas, 6, 'Fit the pulley and hand stand', 'Mentor assembly / one removable lift for both stations')
    area(canvas, 36, 526, 540, 139)
    text(canvas, 53, 645, 'Cord path / side view', 10, TEAL, True)
    stroke(canvas, INK, 1.4)
    canvas.lines([(101, 553, 495, 553), (356, 553, 356, 621)])
    area(canvas, 154, 577, 24, 7, '#CBD7DB')
    circle(canvas, 380, 616, 10, TEAL, fill='#FFFFFF')
    stroke(canvas, ORANGE, 1.5)
    canvas.lines([(163, 583, 376, 625), (390, 616, 390, 566), (371, 566, 430, 566)])
    arrow(canvas, 416, 570, 0, 33)
    text(canvas, 138, 565, 'Drum', 9, INK, True)
    text(canvas, 408, 615, 'Pulley axle at station 9', 9, INK, True)
    text(canvas, 279, 553, 'Guide at 8', 9, INK, True)
    text(canvas, 435, 562, 'Tray tie at 10', 9, INK, True)
    text(canvas, 64, 535, 'Wind cord onto the drum. The free end rises and brings the tray up.', 10, TEAL)

    y = step(canvas, 505, '11  Mount the pulley on a horizontal axle',
             'On the top 13L crossbar, put two pin-with-axle connectors at holes 6 and 8, pin ends down. '
             'Fit an end cross hole of each 3L cross block over the projecting axle, with the block '
             'pointing forward. The middle round holes line up across the robot at station 9. Pass the '
             '5L axle through those holes with a bare 24 mm wheel between them. Bush both outer ends. '
             'The wheel and axle must spin freely together.')
    y = step(canvas, y, '12  Route and tension the cord',
             'Tie one end through an off-center hole in the drum wheel and lead it into the groove. '
             'Run it over the top of the guide wheel, down its front, then to the tray tie bar through '
             'the card hole. With the tray at its bottom stops, leave one wrap on the drum and take up '
             'slack. Keep the winding in a single layer. Mark the cord at the tie bar for each gear '
             'setting so students can reset the slack quickly after a swap.')
    y = step(canvas, y, '13  Assemble the unpowered practice stand',
             'Lay two flat 9L beams side by side, 80 mm apart. Put two flat 13L beams across UNDER them '
             'at 9L holes 1 and 4. Join each crossbar at its holes 2 and 12 with 2L pins. Stand hole 4 is '
             'station 0 and hole 5 is station 1. Fix the frame to the backing on the two risers with '
             'clear space underneath the center. Center the stand on the backing with the input line '
             '65 mm from the rear edge.')
    y = step(canvas, y, '14  Add the hand-driven 12T and transfer the lift',
             'At station 0, fit a 4L axle through crossbar hole 7. Put a full bush below the crossbar. '
             'Above it, slide on the spare 12T and use a 2L axle joiner as the knob. Match its height '
             'to the robot input. Move the whole lift with its four mounting pins and attach it at '
             'stand stations 0 and 1. Mark the winding direction and one quarter-turn on the knob.')
    assert y >= 182
    stand_view(canvas)
    footer(canvas, 'WEEK 6 / PULLEY AND PRACTICE STAND / 4 OF 6')


def stand_view(canvas):
    area(canvas, 36, 59, 540, 116)
    text(canvas, 49, 157, 'Practice stand / top view', 10, TEAL, True)
    for rail_y in (130, 89):
        area(canvas, 139, rail_y - 3, 264, 6, '#CBD7DB')
        for hole in range(9):
            circle(canvas, 151 + hole * 30, rail_y, 2.5, INK, fill='#FFFFFF')
    for hole in (0, 3):
        area(canvas, 147 + hole * 30, 79, 8, 61, '#B9DBD4')
        for rail_y in (130, 89):
            circle(canvas, 151 + hole * 30, rail_y, 2.5, INK, fill='#FFFFFF')
    for hole in (3, 4):
        for rail_y in (130, 89):
            circle(canvas, 151 + hole * 30, rail_y, 3, ORANGE, fill=ORANGE)
    circle(canvas, 241, 110, 8, INK, fill='#FFFFFF')
    text(canvas, 241, 107, '12', 8, INK, True, True)
    text(canvas, 54, 106, 'Rear crossbar', 9, INK)
    text(canvas, 241, 66, '0', 9, INK, True, True)
    text(canvas, 271, 66, '1', 9, INK, True, True)
    text(canvas, 294, 105, 'Four pin holes match the SparkBot.', 9, INK)
    text(canvas, 458, 104, 'Toward tray', 9, TEAL, True)
    arrow(canvas, 458, 119, 67, 0)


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
             'port. Start with the empty tray at the bottom. Start with a slow 45-degree motor command. '
             'Reverse the lift command if the drum feeds out cord. Repeat at the same angle and speed '
             'for both gears. For a swap on the robot, the mentor switches off power and supports the '
             'tray, then the student refits the axle.')
    y = step(canvas, y, '2  Mark the lift height and check the stop',
             'Set the target 8 mm above the low stop. Increase motor travel in small steps '
             'while rehearsing, then record a safe command for each gear. Keep the cord and tray clear of '
             'wheels and gears. If the gear skips, the guide binds or the tray sinks after stopping, fix the '
             'fit or hold before testing with cargo.')
    y = step(canvas, y, '3  Drive forward and raise the loaded tray together',
             'Try one lightweight cube. In the mentor-tested project, start the bounded forward move and '
             'bounded lift move together. Observe both endpoints and confirm Stop and the reset routine. '
             'Use the same short route and same start height for the two ratios. Let students try concurrent '
             'motion only after both gear setups pass separately and the chosen loaded run passes.')
    y = step(canvas, y, 'Connect the calculation to the program',
             'Predict drum degrees = motor degrees x 12 / driven teeth. To move the drum a chosen angle, '
             'compute motor degrees = drum degrees x driven teeth / 12. Students select the tested gear '
             'setting and check whether the tray reaches the height mark before the wheels stop.')
    y = step(canvas, y, 'Run the station swap',
             'Start with the lifts on the practice stands. While build teams compare gears, programming '
             'teams can test the forward route with the lift motor disconnected. Once both groups have had '
             'a build turn, pin each lift back on its robot for the combined tests.')
    y = para(canvas, 36, y, 'Per kit: lift port ____   Wind direction ____   Shared test angle ____   '
             '20T angle ____   36T angle ____   Loaded run passed ____', size=9.7, leading=13)
    assert y >= 72
    link(canvas, 36, 65, 'LEGO Education gear-ratio reference', GEARS)
    footer(canvas, 'WEEK 6 / MENTOR REHEARSAL / 5 OF 6')


def student_card(canvas):
    heading(canvas, 6, 'Swap a gear and test the lift', '15-minute build station / Team __________   Kit __________')
    y = step(canvas, 650, '0-3 min   Count and predict',
             'Find the 12-tooth input gear on the practice stand. Point to the two marked axle positions. '
             'Which driven gear will raise the tray farther for the same turn of the knob? Write your prediction.')
    y = para(canvas, 36, y, 'Our prediction ___________________________________________________________', size=10.5)
    y = step(canvas, y - 14, '3-7 min   Fit the 20-tooth gear',
             'Set the tray on its low stops. Fit the 20T at station 2. Refit the drum and bushes and reset '
             'cord slack as your mentor shows you. With the mesh checked, turn the stand knob one quarter-turn '
             'in the marked winding direction. Record how much the tray rises.')
    y = step(canvas, y, '7-11 min   Try the 36-tooth gear',
             'Return the tray to the low stops. Pull the top bush and drum. Hold the gear underneath and '
             'lift the axle out. Fit the 36T at station 3. Refit the drum and bushes, reset slack, and repeat '
             'the same quarter-turn.')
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

    y = step(canvas, table_top - 107, 'At the robot station   Drive forward while the tray rises',
             'Start both trials from the same tray height. Ask the mentor to use the same short lift command '
             'to compare the gears. For the final run, use your chosen gear and its approved setting. '
             'Success means the tray reaches the height mark by the finish and the cube stays aboard.')
    y = para(canvas, 36, y, 'Chosen gear ____    Lift reached the mark? ____    Cube stayed aboard? ____', size=10.5)
    assert y >= 66
    footer(canvas, 'WEEK 6 / STUDENT BUILD CARD / 6 OF 6')


def main():
    canvas = Canvas(str(OUTPUT), pagesize=letter, invariant=1)
    canvas.setTitle('Week 6 Geared Lift Instructions')
    canvas.setAuthor('MechaRAMS / Cheshire YMCA')
    parts_page(canvas)
    bridge_page(canvas)
    platform_page(canvas)
    pulley_and_stand_page(canvas)
    mentor_test(canvas)
    student_card(canvas)
    canvas.save()


if __name__ == '__main__':
    main()
