"""Export both print-once gyro packets and their Letter components."""
from html import escape
from math import cos, radians, sin
from pathlib import Path
import re

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

from build_w04_w05_print_packets import PREP, PRINTS, Section, indexed_sections

ROOT = Path(__file__).resolve().parents[1]
NAVY = HexColor("#173044")
TEAL = HexColor("#006E75")
PALE = HexColor("#E5F1EF")
GRAY = HexColor("#526675")
RULE = HexColor("#A7BFC0")
GUIDE = PRINTS / "W07_gyro_Build_Guide.pdf"
MAT = PRINTS / "W07_gyro_Angle_Mat.pdf"


def label(c, x, y, message, size=10, bold=False, color=NAVY):
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.setFillColor(color)
    c.drawString(x, y, message)


def wrap(c, y, body, size=11, x=40, width=532, leading=None):
    style = ParagraphStyle("copy", fontName="Helvetica", textColor=NAVY,
                           fontSize=size, leading=leading or size * 1.35)
    paragraph = Paragraph(body, style)
    _, height = paragraph.wrap(width, 700)
    if y - height < 36:
        raise ValueError(f"Page content overflows at {body[:60]}")
    paragraph.drawOn(c, x, y - height)
    return y - height - 9


def inline(line):
    # The classroom pages refer to the Markdown edition for clickable links.
    line = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", line)
    line = escape(line.replace("→", " / ").replace("×", " x "))
    line = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", line)
    return re.sub(r"`([^`]+)`", r'<font name="Courier">\1</font>', line)


def head(c, week, kind, title):
    label(c, 40, 749, f"WEEK {week}  /  {kind.upper()}", 10, True, TEAL)
    label(c, 40, 713, title, 25, True)
    c.setStrokeColor(RULE)
    c.line(40, 695, 572, 695)
    return 674


def finish(c):
    label(c, 40, 25, "MechaRAMS  /  Cheshire YMCA", 8, color=GRAY)
    label(c, 510, 25, f"Page {c.getPageNumber()}", 8, color=GRAY)
    c.showPage()


def canvas_for(path, title):
    c = Canvas(str(path), pagesize=letter, invariant=1)
    c.setTitle(title)
    c.setAuthor("MechaRAMS / Cheshire YMCA")
    return c


def hole(c, x, y, text="", radius=5):
    c.setStrokeColor(TEAL)
    c.setFillColor(white)
    c.circle(x, y, radius, stroke=1, fill=1)
    if text:
        label(c, x - 7, y - 18, text, 8, color=GRAY)


def bar(c, x, y, w, h):
    c.setStrokeColor(TEAL)
    c.setFillColor(PALE)
    c.roundRect(x, y, w, h, 5, stroke=1, fill=1)


def sight_diagram(c, y):
    bar(c, 52, y-56, 246, 25)
    label(c, 52, y-21, "Top view of sight beam", 10, True)
    for n in range(5):
        x = 70 + 35*n
        hole(c, x, y-44, str(n+1))
    for x in (70, 140):
        c.setFillColor(TEAL)
        c.circle(x, y-44, 4, fill=1, stroke=0)
    c.setStrokeColor(TEAL)
    c.setDash(3, 3)
    c.line(57, y-44, 304, y-44)
    c.setDash()
    label(c, 323, y-40, "Look along both tape marks.")
    label(c, 323, y-57, "Pin holes 1 and 3 to the dock.")
    label(c, 52, y-94, "Place one tape mark near each end, over the hole centers.", 10)
    label(c, 52, y-111, "The sight can sit off-center if it points parallel to the chassis.", 10)
    return y - 138


def draw_source(c, s, y):
    for line in filter(str.strip, s.splitlines()):
        if line.startswith("#") or line.startswith("| ---"):
            continue
        if line.startswith("|"):
            continue
        y = wrap(c, y, inline(line), 10.5, leading=14)
    return y


def build_guide():
    source = (PREP / "W07_gyro_Build_Guide.md").read_text(encoding="utf-8")
    first, mounts, holder, calibration, scoring = re.split(
        r"\n## (?:Prepare the mounts|Build a removable sight|Calibrate both robots|Read the angle mat)\n", source)
    c = canvas_for(GUIDE, "Week 7 Sight Build and Gyro Calibration")
    pages = [
        ("Set up the basic SparkBot", first + mounts, None),
        ("Build a removable sight", holder, sight_diagram),
        ("Calibrate both robots", calibration, None),
        ("Read the angle mat", scoring, None),
    ]
    for title, section, diagram in pages:
        y = head(c, 7, "Build and calibration", title)
        if diagram:
            y = diagram(c, y)
        y = draw_source(c, section, y)
        if section == scoring:
            for kit in ("A", "B"):
                y = wrap(c, y-6, f"<b>Kit {kit}</b> &nbsp; Yaw sign _____ Jog sign _____ Wheel degrees _____", 11)
                y = wrap(c, y, "Wheel aim ____°   Gyro aim ____°   Route pass? ____", 11)
        finish(c)
    c.save()


def angle_point(angle, radius):
    return ((20 + radius*sin(radians(angle)))*cm,
            (15 + radius*cos(radians(angle)))*cm)


def print_fan(c):
    center = angle_point(0, 0)
    outer = 16
    c.setStrokeColor(RULE)
    c.arc((20-outer)*cm,(15-outer)*cm,(20+outer)*cm,(15+outer)*cm,-25,230)
    for angle in range(-115, 116, 5):
        outer_point = angle_point(angle, outer)
        inner = angle_point(angle, outer-(.65 if angle % 15 == 0 else .37))
        c.setStrokeColor(NAVY if angle % 15 == 0 else RULE)
        c.line(*inner,*outer_point)
        if angle % 15 == 0 and angle not in (-90,-45,0,45,90):
            x,y = angle_point(angle, outer+1.05)
            label(c,x-8,y-3,f"{angle:+}°",8)
    for a in (-90,-45,0,45,90):
        c.setStrokeColor(TEAL)
        c.setLineWidth(1.05)
        c.line(*center,*angle_point(a,outer))
    c.circle(*center,5,stroke=1)
    label(c, 20.4*cm, 14.35*cm,"AXLE MIDPOINT",8,True,TEAL)
    label(c, 20.35*cm, 32.35*cm,"HOME  0°",13,True,TEAL)
    label(c, 7.3*cm, 27.4*cm,"BRIDGE  -45°",11,True,TEAL)
    label(c, 31.2*cm, 27.4*cm,"BEACON  +45°",11,True,TEAL)
    label(c, 30.65*cm, 15.55*cm,"TOWER  +90°",11,True,TEAL)
    label(c, 3.5*cm, 15.55*cm,"-90°",10,True,TEAL)
    c.setStrokeColor(NAVY)
    c.line(2*cm,3*cm,7*cm,3*cm)
    for k in (2,7):
        c.line(k*cm,2.8*cm,k*cm,3.2*cm)
    label(c,2*cm,3.4*cm,"5 cm print gauge",9)
    label(c,2*cm,6.6*cm,"Center the drive axle at the pivot.",10)
    label(c,2*cm,5.8*cm,"Sight along both marks when the robot stops.",10)


def make_mat():
    c = canvas_for(MAT, "Gyro Angle Mat / Four Letter Tiles")
    tile = 20*cm
    w,h = letter
    left,bottom = (w-tile)/2,(h-tile)/2
    for row,row_name in enumerate(("A","B")):
        for col,col_name in enumerate(("LEFT","RIGHT")):
            label(c,left,bottom+tile+15,f"{row_name}-{col_name} / Cut solid border",10,True)
            label(c,left,20,"US Letter / Actual Size 100% / A row at the near edge",9)
            c.saveState()
            path=c.beginPath()
            path.rect(left,bottom,tile,tile)
            c.clipPath(path,stroke=0)
            c.translate(left-col*tile,bottom-row*tile)
            print_fan(c)
            c.restoreState()
            c.setStrokeColor(NAVY)
            c.rect(left,bottom,tile,tile)
            for tick in (4,10,16):
                pos = tick*cm
                for start,side in ((left,1),(left+tile,-1)):
                    c.line(start,bottom+pos,start+side*10,bottom+pos)
                for start,side in ((bottom,1),(bottom+tile,-1)):
                    c.line(left+pos,start,left+pos,start+side*10)
            c.showPage()
    c.save()


def from_markdown(path, source, week, kind, title, *, diagram=None):
    c = canvas_for(path, title)
    y = head(c, week, kind, title)
    if diagram:
        y = diagram(c, y)
    lines = source.read_text(encoding="utf-8").splitlines()
    for line in filter(str.strip, lines[1:]):
        if line.startswith("- "):
            line = "[  ] " + line[2:]
        y = wrap(c, y, inline(line))
    finish(c)
    c.save()


def team_sheet(path, week):
    title = "Aim at the beacon" if week == 7 else "Show your heading route"
    c = canvas_for(path,title)
    y = head(c,week,"Team sheet",title)
    prompts = [
         "Team ___________   Kit ___________   Project ______________________________",
         "Sight length and mounting spot __________________________________________",
    ]
    if week == 7:
        prompts += [
            "Start at HOME. Target +90°. Measure both methods with the same sight and mat.",
            "Wheel trial 1     Mat _____°      Error _____°      Wheel trial 2     Mat _____°      Error _____°",
            "Gyro trial 1       Mat _____°      Error _____°      Gyro trial 2       Mat _____°      Error _____°",
            "What made the sight easier to aim? ________________________________________",
            "The key __________________ maps to this heading __________________________",
            "Predict how far the chassis turns from beacon (45°) to tower (90°) _____________",
            "One extra station we'd try _________________________________________________",
            "Save your tested project and record. Label the sight for Week 8.",
        ]
    else:
        prompts += [
            "Saved station order _______________________________________________________",
            "Predict each heading ______________________________________________________",
            "Observed mat headings ____________________________________________________",
            "Rehearsal result ___________________   Live result ___________________________",
            "Who explains the route? _____________   Who explains the code? ______________",
            "Who explains the sight? ______________   Next test __________________________",
            "0:00-0:45 explain / 0:45-2:00 run and report / 2:00-3:00 question / 3:00-4:00 reset.",
        ]
    for prompt in prompts:
        y = wrap(c,y,escape(prompt))
        y -= 15
    finish(c)
    c.save()


def make_packet(week):
    stem = "W07_gyro" if week == 7 else "W08_showcase"
    checklist = PREP / f"{stem}_Checklist.pdf"
    team = PRINTS / f"{stem}_Team_Sheet.pdf"
    card = PRINTS / f"{stem}_Build_Card.pdf"
    from_markdown(checklist, checklist.with_suffix(".md"), week, "Mentor checklist",
                  "Aim at the beacon setup" if week == 7 else "Gyro showcase setup")
    from_markdown(card, card.with_suffix(".md"), week, "Build card",
                  "Two pins, one sight line" if week == 7 else "Show how you aimed",
                  diagram=sight_diagram if week == 7 else None)
    team_sheet(team, week)
    plan = [Section("Mentor checklist", checklist)]
    if week == 7:
        plan.append(Section("Illustrated build and calibration", GUIDE, 1, 4))
    plan.extend([Section(f"Kit {kit} mat tiles", MAT, 1, 4) for kit in ("A", "B")])
    plan += [Section("Team sheets, four plus spare", team, copies=5),
             Section("Cards, one per team", card, copies=4)]
    if week == 8:
        plan.append(Section("Final checks, twelve plus two spares",
                            PRINTS / "Final_Check.pdf", copies=14))
    plan.append(Section("Attendance", PRINTS / "Attendance.pdf"))
    writer = PdfWriter()
    writer.add_metadata({"/Title": f"Week {week} Gyro Print Packet"})
    writer.create_viewer_preferences()
    writer.viewer_preferences[NameObject("/PrintScaling")] = NameObject("/None")
    writer.viewer_preferences[NameObject("/Duplex")] = NameObject("/Simplex")
    for part, start, _ in indexed_sections(plan):
        reader = PdfReader(part.source)
        for _ in range(part.copies):
            for idx in range(part.first - 1, part.last):
                writer.add_page(reader.pages[idx])
        writer.add_outline_item(title=part.label, page_number=start-1)
    writer.write(PRINTS / f"W{week:02}_Class_Print_Packet.pdf")


if __name__ == "__main__":
    build_guide()
    make_mat()
    make_packet(7)
    make_packet(8)
