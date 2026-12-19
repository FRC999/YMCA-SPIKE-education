"""Render two full-size race lanes and the Week 8 print-once packet."""
from html import escape

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.units import cm
from reportlab.pdfgen.canvas import Canvas

from build_w04_w05_print_packets import PREP, PRINTS, Section, indexed_sections
from build_w07_gyro_prints import bar, hole, canvas_for, head, finish, label, wrap, inline, RULE, TEAL, NAVY

WIDTH = 24
LENGTH = 160
TILE_LENGTH = 20
START = 15
FINISH = (120, 130)
COLORS = {
    "red": "#E72327", "blue": "#235FD5",
    "green": "#1BA447", "yellow": "#FFD830",
}
COURSES = {
    "A": [(28, 34, "red"), (44, 49, "blue"), (58, 64, "red"),
          (74, 79, "green"), (91, 97, "yellow"), (108, 113, "blue")],
    "B": [(26, 31, "green"), (40, 46, "yellow"), (55, 60, "blue"),
          (68, 74, "green"), (85, 90, "red"), (103, 109, "yellow")],
}
STEM = "W08_color_race"


def course_path(name):
    return PRINTS / f"W08_Color_Race_Field_{name}.pdf"


def corner(c, x, y, dx, dy):
    c.setStrokeColor(NAVY)
    c.setLineWidth(.65)
    c.line(x,y,x+dx*8,y)
    c.line(x,y,x,y+dy*8)


def field(name):
    path = course_path(name)
    c = Canvas(str(path), pagesize=landscape(letter), invariant=1)
    c.setTitle(f"Color Discovery Race / Field {name} / Actual size")
    w,h = landscape(letter)
    x,y = (w-WIDTH*cm)/2, (h-TILE_LENGTH*cm)/2
    count = LENGTH//TILE_LENGTH
    stripes = COURSES[name]+[(FINISH[0],FINISH[1],"black")]
    assert set(color for _,_,color in COURSES[name]) == set(COLORS)
    for tile in range(count):
        # Use the wider landscape side margins for labels and the scale,
        # leaving them inside typical desktop-printer margins.
        c.saveState()
        c.translate(x-12,y+12*cm)
        c.rotate(90)
        label(c,0,0,f"FIELD {name} / TILE {tile+1} OF {count}",10,True,TEAL)
        c.restoreState()
        c.saveState()
        clip=c.beginPath()
        clip.rect(x,y,WIDTH*cm,TILE_LENGTH*cm)
        c.clipPath(clip,stroke=0)
        c.translate(x,y-tile*TILE_LENGTH*cm)
        for low,high,color in stripes:
            c.setFillColor(HexColor(COLORS.get(color, "#000000")))
            c.rect(0,low*cm,WIDTH*cm,(high-low)*cm,stroke=0,fill=1)
        # Only marks at the far sides. The sensor should cross unmarked white gaps.
        c.setStrokeColor(TEAL)
        c.setLineWidth(1)
        for mark in (START,145):
            for edge,sign in ((0,1),(WIDTH,-1)):
                c.line(edge*cm,mark*cm,(edge+sign*.75)*cm,mark*cm)
        if tile == 0:
            label(c,.4*cm,START*cm-13,"START",9,True,TEAL)
            label(c,.4*cm,4*cm,"Drive toward the next tile.",9,color=NAVY)
        if tile == 7:
            label(c,.4*cm,145*cm-14,"LIMIT CHECK",8,True,TEAL)
        c.restoreState()
        # The cuts have guide marks at the corners, with no dark horizontal line across the lane.
        for xx,dx in ((x,1),(x+WIDTH*cm,-1)):
            for yy,dy in ((y,1),(y+TILE_LENGTH*cm,-1)):
                corner(c,xx,yy,dx,dy)
            for dy in (5,10,15):
                c.setStrokeColor(RULE)
                c.line(xx,y+dy*cm,xx-5*dx,y+dy*cm)
        c.setStrokeColor(NAVY)
        c.line(x-9,y+cm,x-9,y+6*cm)
        for edge in (y+cm,y+6*cm):
            c.line(x-12,edge,x-6,edge)
        c.saveState()
        c.translate(x-15,y+7*cm)
        c.rotate(90)
        label(c,0,0,"5 cm gauge",9)
        c.restoreState()
        c.saveState()
        c.translate(x+WIDTH*cm+15,y+cm)
        c.rotate(90)
        label(c,0,0,"Mark tile number on back. Cut at corners. Next tile toward top.",9)
        c.restoreState()
        c.showPage()
    c.save()


def mount_sketch(c,y):
    # Side view of a possible two-anchor bracket. Chassis hole positions vary by kit.
    c.setStrokeColor(RULE)
    c.line(55,y-137,550,y-137)
    label(c,55,y-151,"Floor / race mat",9,color=NAVY)
    bar(c,65,y-68,186,18)
    for x in (82,106,130,154,178,202,226):
        hole(c,x,y-59,radius=4)
    bar(c,175,y-111,22,61)
    bar(c,175,y-113,92,20)
    for x in (215,239):
        hole(c,x,y-103,radius=4)
    c.setStrokeColor(TEAL)
    c.setFillColor(HexColor("#CCDDE2"))
    c.roundRect(251,y-117,53,33,5,stroke=1,fill=1)
    c.setFillColor(NAVY)
    c.circle(277,y-116,3.8,fill=1,stroke=0)
    c.setStrokeColor(TEAL)
    c.line(304,y-90,334,y-69)
    c.line(310,y-117,310,y-137)
    c.line(306,y-117,314,y-117)
    c.line(306,y-137,314,y-137)
    label(c,325,y-130,"10-20 mm starting height",10,True)
    label(c,70,y-40,"Fixed chassis rail",10,True)
    label(c,325,y-96,"Optical face down",10)
    label(c,325,y-64,"Cable secured above wheels",10)
    label(c,70,y-87,"Two anchors and brace",9.5)
    return y-168


def page_from_markdown(path, source, title, kind):
    c=canvas_for(path,title)
    y=head(c,8,kind,title)
    if kind == "Build card":
        y=mount_sketch(c,y)
    for line in filter(str.strip,source.read_text(encoding="utf-8").splitlines()[1:]):
        if line.startswith("- "):
            line="[  ] "+line[2:]
        y=wrap(c,y,inline(line),11 if kind == "Team sheet" else 10.7,leading=16)
        if kind == "Team sheet":
            y-=7
    finish(c)
    c.save()


def guide():
    source=(PREP/f"{STEM}_Guide.md").read_text(encoding="utf-8")
    sections=source.split("\n## ")
    titles=("Mechanical and electrical setup","What students code","Calibration and speed","Run and score")
    c=canvas_for(PRINTS/f"{STEM}_Guide.pdf","Color Discovery Race instructor guide")
    for i,(title,section) in enumerate(zip(titles,sections[1:])):
        y=head(c,8,"Instructor guide",title)
        if i==0:
            y=wrap(c,y,inline(sections[0].split("\n\n")[1]),10.7)
            y=mount_sketch(c,y)
        for line in filter(str.strip,section.splitlines()[1:]):
            y=wrap(c,y,inline(line),10.7,leading=14.5)
        finish(c)
    c.save()


def results():
    c=canvas_for(PRINTS/f"{STEM}_Results.pdf","Race results")
    y=head(c,8,"Mentor record","Color Discovery Race results")
    y=wrap(c,y,"Start timing at first wheel movement. Stop timing at a full stop. A qualified run reports all four colors, stays in the lane autonomously, and leaves the sensor on black.",10.7)
    for team in (1,2):
        y=wrap(c,y-8,f"<b>Team {team}</b> &nbsp; Kit __________ &nbsp; Speed ______ &nbsp; Sampling delay ______ ms",11)
        for n,name in enumerate(("A","B") if team==1 else ("B","A"),1):
            y=wrap(c,y,f"Round {n} / field {name} &nbsp; Colors seen __________________ &nbsp; Count ____ &nbsp; Time _____ s",10.5)
            y=wrap(c,y,"On black? ______ &nbsp; Autonomous/in lane? ______ &nbsp; Qualified? ______",10.5)
            y=wrap(c,y,"Observed failure or result _________________________________________________",10.5)
        y=wrap(c,y,"Two qualified times total _____ s &nbsp; Qualified runs _____ / 2",10.5)
    y=wrap(c,y-8,"Result ____________________ &nbsp; Evidence __________________________________________",10.5)
    finish(c)
    c.save()


def packet():
    checklist=PREP/f"{STEM}_Checklist.pdf"
    team=PRINTS/f"{STEM}_Team_Sheet.pdf"
    card=PRINTS/f"{STEM}_Build_Card.pdf"
    page_from_markdown(checklist,checklist.with_suffix(".md"),"Color Discovery Race setup","Mentor checklist")
    page_from_markdown(team,team.with_suffix(".md"),"Color Discovery Race","Team sheet")
    page_from_markdown(card,card.with_suffix(".md"),"Attach, wire and test","Build card")
    plan=[
        Section("Mentor checklist",checklist),
        Section("Instructor guide",PRINTS/f"{STEM}_Guide.pdf",1,4),
        Section("Field A / eight tiles",course_path("A"),1,8),
        Section("Field B / eight tiles",course_path("B"),1,8),
        Section("Team sheets (two plus spare)",team,copies=3),
        Section("Build/wire cards (two plus spare)",card,copies=3),
        Section("Race results",PRINTS/f"{STEM}_Results.pdf"),
        Section("Attendance",PRINTS/"Attendance.pdf"),
    ]
    writer=PdfWriter()
    writer.add_metadata({"/Title":"Week 8 Color Discovery Race Class Print Packet"})
    writer.create_viewer_preferences()
    writer.viewer_preferences[NameObject("/PrintScaling")]=NameObject("/None")
    writer.viewer_preferences[NameObject("/Duplex")]=NameObject("/Simplex")
    for part,start,_ in indexed_sections(plan):
        reader=PdfReader(part.source)
        for _ in range(part.copies):
            for i in range(part.first-1,part.last):
                writer.add_page(reader.pages[i])
        writer.add_outline_item(title=part.label,page_number=start-1)
    assert len(writer.pages)==29
    writer.write(PRINTS/"W08_Class_Print_Packet.pdf")


if __name__=="__main__":
    for name in COURSES:
        field(name)
    guide()
    results()
    packet()
