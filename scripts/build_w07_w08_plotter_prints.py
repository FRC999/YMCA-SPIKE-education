"""Export both print-once plotter packets and their Letter components."""
from html import escape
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
GUIDE = PRINTS / "W07_plotter_Build_Guide.pdf"
MAT = PRINTS / "W07_plotter_Mat.pdf"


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


def mounting_diagram(c, y):
    bar(c, 47, y-71, 246, 24)
    bar(c, 153, y-20, 140, 23)
    label(c, 44, y-34, "Chassis end and spacer", 9, True)
    label(c, 303, y-66, "11L backbone")
    label(c, 306, y-15, "Fixed motor case", 9, True)
    for i in range(11):
        hole(c, 60+i*22, y-59, str(i+1), 4)
    c.setStrokeColor(NAVY)
    for x in (60, 148):
        c.line(x, y-53, x, y-38)
    for x in (170, 236):
        c.line(x, y-46, x, y-20)
    label(c, 47, y-102, "Pin all three layers at 1 and 5. Tie the case near 6 and 9.", 9)
    return y - 121


def holder_diagram(c, y):
    bar(c, 62, y-111, 139, 20)
    bar(c, 154, y-109, 50, 17)
    bar(c, 180, y-106, 24, 90)
    for i in range(5):
        hole(c, 73+i*29, y-101, f"R{i+1}", 5)
    for i in range(1, 4):
        hole(c, 189, y-101+i*24)
        label(c, 150, y-104+i*24, f"V{i+1}", 9)
    label(c, 208, y-103, "V1 / elbow")
    label(c, 68, y-79, "Axle at R1", 9, True)
    label(c, 83, y-63, "Key pin at R2", 9)
    bar(c, 280, y-98, 12, 83)
    c.setStrokeColor(TEAL)
    c.line(280, y-98, 286, y-114)
    c.line(292, y-98, 286, y-114)
    c.setStrokeColor(GRAY)
    for off in (35, 80):
        c.line(280, y-off, 292, y-off)
    label(c, 308, y-48, "Foam and two bands hold the tool.")
    label(c, 308, y-72, "Add a V-fold shim for the pencil.")
    label(c, 64, y-149, "Axle stack, outside to motor", 9, True)
    label(c, 64, y-167, "Bush / R1 / keyed cross hole / bush / motor output", 10)
    return y - 187


def build_guide():
    source = (PREP / "W07_plotter_Build_Guide.md").read_text(encoding="utf-8")
    first, assembly, holder, calibration = re.split(
        r"\n## (?:Mentor preassembly|Student holder|Calibrate each kit)\n", source)
    c = canvas_for(GUIDE, "Week 7 Plotter Build and Calibration")
    pages = [
        ("Parts for the plotter", first, None),
        ("Assemble the powered pivot", assembly, mounting_diagram),
        ("Make the two-tool holder", holder, holder_diagram),
        ("Calibrate each plotter", calibration, None),
    ]
    for title, section, diagram in pages:
        y = head(c, 7, "Build and calibration", title)
        if diagram:
            y = diagram(c, y)
        for line in filter(str.strip, section.splitlines()):
            if line.startswith("#") or line.startswith("| ---"):
                continue
            if line.startswith("|"):
                fields = [value.strip() for value in line.strip("|").split("|")]
                line = "  /  ".join(fields)
                if not any(fields[1:]):
                    continue
            y = wrap(c, y, inline(line), 10.5,
                     leading=13.5)
        if section == calibration:
            y -= 3
            for kit in ("A", "B"):
                y = wrap(c, y, f"<b>Kit {kit}</b> &nbsp; UP _____ DOWN _____ SIGN _____ "
                         "360° readings _____ / _____ / _____ mm &nbsp; Mean _____", 10)
                y = wrap(c, y, "Marker depth _____ Pencil depth _____ "
                         "Sample 1 _____ Sample 2 _____", 10)
        finish(c)
    c.save()


def make_mat():
    c = canvas_for(MAT, "Robot Plotter Mat / Four Letter Tiles")
    tile_w, tile_h = 18*cm, 24*cm
    w, h = letter
    left, bottom = (w-tile_w)/2, (h-tile_h)/2
    for row, row_name in enumerate(("A", "B")):
        for col, col_name in enumerate(("LEFT", "RIGHT")):
            label(c, left, bottom+tile_h+14, f"{row_name}-{col_name} / Cut solid border", 10, True)
            label(c, left, 19, "US Letter · Actual Size 100% · A row at the near edge", 9)
            c.saveState()
            path = c.beginPath()
            path.rect(left, bottom, tile_w, tile_h)
            c.clipPath(path, stroke=0)
            c.translate(left-col*tile_w, bottom-row*tile_h)
            c.setStrokeColor(TEAL)
            c.setLineWidth(1)
            # Letter drawing sheet, long dimension along the heading.
            c.rect(7.205*cm, 5*cm, 21.59*cm, 27.94*cm)
            c.setDash(4, 4)
            c.line(18*cm, 5*cm, 18*cm, 34*cm)
            c.setDash()
            for dx in (-1, 1):
                c.line((18+dx)*cm, 34*cm, 18*cm, 36*cm)
            c.line(18*cm, 34*cm, 18*cm, 36*cm)
            c.circle(18*cm, 7.5*cm, 6, stroke=1)
            for x in (7.205, 28.795):
                direction = -1 if x < 18 else 1
                c.line(x*cm, 7.5*cm, (x+direction)*cm, 7.5*cm)
            label(c, 5.55*cm, 7.82*cm, "TIP", 8, True, TEAL)
            label(c, 29.15*cm, 7.82*cm, "TIP", 8, True, TEAL)
            label(c, 9.2*cm, 6.7*cm, "PEN START", 11, True, TEAL)
            label(c, 19*cm, 35*cm, "DRIVE THIS WAY", 13, True, TEAL)
            label(c, 8*cm, 2.7*cm, "Tip at PEN START. Square the robot to the arrow.", 9)
            label(c, 19*cm, 30*cm, "Tape a fresh Letter sheet in this outline.", 9)
            c.line(2*cm, 2*cm, 7*cm, 2*cm)
            for tick in (2, 7):
                c.line(tick*cm, 1.8*cm, tick*cm, 2.2*cm)
            label(c, 2*cm, 2.35*cm, "5 cm print gauge", 9)
            c.restoreState()
            c.setStrokeColor(NAVY)
            c.rect(left, bottom, tile_w, tile_h)
            for tick in (4, 12, 20):
                y = bottom+tick*cm
                for x, sign in ((left, 1), (left+tile_w, -1)):
                    c.line(x, y, x+sign*10, y)
            for tick in (4, 9, 14):
                x = left+tick*cm
                for y, sign in ((bottom, 1), (bottom+tile_h, -1)):
                    c.line(x, y, x, y+sign*10)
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
    title = "Plotter test and save" if week == 7 else "Showcase run and reflection"
    c = canvas_for(path, title)
    y = head(c, week, "Team sheet", title)
    y = wrap(c, y, "Team ___________    Kit ___________    Project ______________________________")
    y = wrap(c, y, "Pattern key __________  Tool and depth mark _________________________________")
    y = wrap(c, y, "PEN_UP ______  PEN_DOWN ______  FORWARD_SIGN ______  DRIVE_MM_PER_360 ______")
    if week == 7:
        prompts = [
            "Draw the expected marks and gaps. Target for sample: ink 44 mm / gap 22 mm / ink 44 mm.",
            "Sample run 1     Ink ______ mm     Clear gap ______ mm     Ink ______ mm",
            "Sample run 2     Ink ______ mm     Clear gap ______ mm     Ink ______ mm",
            "Did the arm finish UP? ______   Which dictionary key did you select? ___________",
            "What did your shim change? What did you notice when you fitted the pencil?",
            'In pen_actions, the key "gap" retrieves _______________________________',
            'Which key in patterns do you want to draw next? ________________________',
            "Save the project, holder, depth mark and one drawing for Week 8.",
        ]
    else:
        prompts = [
            "Predict what will appear. Mark which spaces should stay clear.",
            "Rehearsal result __________________________________________________________",
            "Live result _______________________________________________________________",
            "Who explains the drawing? _____________   Who explains the code? _____________",
            "Who explains the holder or tool choice? ____________   Next test _________________",
            "0:00-0:45 explain / 0:45-2:00 draw and report / 2:00-3:00 question / 3:00-4:00 reset.",
        ]
    for i, prompt in enumerate(prompts):
        y = wrap(c, y, escape(prompt))
        if i == 0:
            c.setStrokeColor(RULE)
            c.rect(40, y-100, 532, 95)
            y -= 116
        else:
            y -= 12
    finish(c)
    c.save()


def make_packet(week):
    stem = "W07_plotter" if week == 7 else "W08_showcase"
    checklist = PREP / f"{stem}_Checklist.pdf"
    team = PRINTS / f"{stem}_Team_Sheet.pdf"
    card = PRINTS / f"{stem}_Build_Card.pdf"
    from_markdown(checklist, checklist.with_suffix(".md"), week, "Mentor checklist",
                  "Robot plotter setup" if week == 7 else "Plotter showcase setup")
    from_markdown(card, card.with_suffix(".md"), week, "Build card",
                  "One holder, two tools" if week == 7 else "Show how your plotter works",
                  diagram=holder_diagram if week == 7 else None)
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
    writer.add_metadata({"/Title": f"Week {week} Plotter Print Packet"})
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
