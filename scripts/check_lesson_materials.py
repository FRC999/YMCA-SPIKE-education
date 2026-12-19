"""Check complete lesson sets and embedded notes using only standard Python.

This checks file/content agreement, not layout or real hardware behavior.
"""
from pathlib import Path
import ast
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from build_w06_crane_starter import MENTOR, STARTER, starter_text
import build_w07_gyro_starter as gyro
import build_w08_color_race_starter as race

ROOT = Path(__file__).resolve().parents[1]
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
LESSONS = ['W01_signal', 'W02_delivery', 'W03_dance', 'W04_cone_rematch',
           'W05_marker', 'W06_lift', 'W07_gyro', 'W08_color_race']


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()


def check():
    errors = []
    for name in LESSONS:
        files = [f'03_Presentations/{name}.{ext}' for ext in ('pptx', 'pdf')]
        files += [f'01_Instructor/Speaker_Notes/{name}_Speaker_Notes.{ext}'
                  for ext in ('docx', 'md')]
        program = 'W06_crane' if name == 'W06_lift' else name
        files.append(f'04_Python/{program}.py')
        if name == 'W04_cone_rematch':
            files += ['02_Student/Printouts/W04_Cone_Rematch.pdf',
                      '02_Student/Printouts/W04_Cone_Rematch_Full_Size_Field.pdf',
                      '02_Student/Printouts/W04_Class_Print_Packet.pdf',
                      '01_Instructor/Class_Preparation/W04_cone_rematch_Guide.md']
        elif name == 'W05_marker':
            files += ['02_Student/Printouts/W05_Sensor_Mission.pdf',
                      '02_Student/Printouts/W05_Delivery_Strip_Full_Size_Field.pdf',
                      '02_Student/Printouts/W05_Class_Print_Packet.pdf',
                      '04_Python/W05_distance_demo.py',
                      '01_Instructor/Class_Preparation/W05_sensor_mission_Guide.md']
        else:
            build_card = 'W06_crane' if name == 'W06_lift' else name
            files += [f'02_Student/Printouts/{build_card}_Build_Card.md',
                      f'02_Student/Printouts/{name}_Build_Card.pdf']
            files += [f'01_Instructor/Class_Preparation/{name}_Checklist.{ext}'
                      for ext in ('md', 'pdf')]
            if name == 'W08_color_race':
                files += ['02_Student/Printouts/W08_color_race_Team_Sheet.pdf',
                          '02_Student/Printouts/W08_Class_Print_Packet.pdf',
                          '04_Python/W08_color_race_starter.py',
                          '02_Student/Printouts/W08_Color_Race_Field_A.pdf',
                          '02_Student/Printouts/W08_Color_Race_Field_B.pdf',
                          '02_Student/Printouts/W08_color_race_Guide.pdf',
                          '01_Instructor/Class_Preparation/W08_color_race_Guide.md',
                          '02_Student/Printouts/W08_color_race_Results.pdf']
            else:
                files.append(f'02_Student/Printouts/{name}_Team_Sheet.pdf')
            if name == 'W07_gyro':
                files += ['04_Python/W07_gyro_starter.py',
                          '01_Instructor/Class_Preparation/W07_gyro_Build_Guide.md',
                          '02_Student/Printouts/W07_gyro_Build_Guide.pdf',
                          '02_Student/Printouts/W07_gyro_Angle_Mat.pdf',
                          '02_Student/Printouts/W07_Class_Print_Packet.pdf']
            if name == 'W06_lift':
                files += ['02_Student/Printouts/W06_Lift_Full_Size_Field.pdf',
                          '02_Student/Printouts/W06_Class_Print_Packet.pdf',
                          '01_Instructor/Class_Preparation/W06_Crane_Guide.md',
                          '04_Python/W06_crane_starter.py']
        missing = [f for f in files if not (ROOT/f).is_file()]
        if missing:
            errors.extend('Missing: '+f for f in missing)
            continue
        for file in files:
            if file.endswith('.py'):
                ast.parse((ROOT/file).read_text(encoding='utf-8-sig'))
        if name == 'W06_lift' and STARTER.read_text(encoding='utf-8') != starter_text(MENTOR.read_text(encoding='utf-8')):
            errors.append('Week 6 starter is out of sync. Run python scripts/build_w06_crane_starter.py.')
        if name == 'W07_gyro' and gyro.STARTER.read_text(encoding='utf-8') != gyro.starter_text(gyro.MENTOR.read_text(encoding='utf-8')):
            errors.append('Week 7 starter is out of sync. Run python scripts/build_w07_gyro_starter.py.')
        if name == 'W08_color_race' and race.STARTER.read_text(encoding='utf-8') != race.starter_text(race.MENTOR.read_text(encoding='utf-8')):
            errors.append('Week 8 starter is out of sync. Run python scripts/build_w08_color_race_starter.py.')
        with ZipFile(ROOT/f'01_Instructor/Speaker_Notes/{name}_Speaker_Notes.docx') as z:
            body = ET.fromstring(z.read('word/document.xml'))
            paragraphs = [''.join((t.text or '') if t.tag == W+'t' else
                                  '\n' if t.tag == W+'br' else
                                  '\t' if t.tag == W+'tab' else '' for t in p.iter())
                          for p in body.iter(W+'p')]
        sections = []; current = []
        for p in paragraphs:
            if re.match(r'^Slide \d+ ', p):
                sections.append(current); current = [p]
            elif p.strip():
                current.append(p)
        sections.append(current)
        expected_count = {'W02_delivery': 15, 'W03_dance': 7}.get(name, 6)
        if len(sections) != expected_count + 1:
            errors.append(f'{name}: expected preparation plus {expected_count} slide sections')
            continue
        with ZipFile(ROOT/f'03_Presentations/{name}.pptx') as z:
            slide_files = [f for f in z.namelist()
                           if re.fullmatch(r'ppt/slides/slide\d+.xml', f)]
            if len(slide_files) != expected_count:
                errors.append(f'{name}: expected {expected_count} slides')
            for i in range(1, expected_count + 1):
                if not sections[i][0].startswith(f'Slide {i} '):
                    errors.append(f'{name}: note section order {i}')
                try:
                    tree = ET.fromstring(z.read(f'ppt/notesSlides/notesSlide{i}.xml'))
                except KeyError:
                    errors.append(f'{name}: missing embedded notes on slide {i}')
                    continue
                embedded = norm(' '.join(t.text or '' for t in tree.iter(A+'t')))
                expected = sections[0]+sections[1] if i == 1 else sections[i]
                if norm(' '.join(expected)) not in embedded:
                    errors.append(f'{name}: slide {i} notes differ from DOCX')
        print(f'{name}: material set and {expected_count} note sections checked')
    if errors:
        raise SystemExit('\n'.join(errors))
    print('All eight lesson sets agree. Hardware rehearsal remains separate.')


if __name__ == '__main__':
    check()
