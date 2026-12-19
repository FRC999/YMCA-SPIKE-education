# Build current class print files

Run these commands from the repository root with ReportLab and pypdf installed. Each row links the script to the files mentors use. See [maintenance](../MAINTENANCE.md) for the other weeks and the review process.

| Run in this order | Published files |
| --- | --- |
| `python scripts/build_w04_w05_mission_prints.py` | [Week 5 mission card](../02_Student/Printouts/W05_Sensor_Mission.pdf) and [Week 4 cone card](../02_Student/Printouts/W04_Cone_Rematch.pdf) |
| `python scripts/build_w05_full_size_field.py` | [Week 5 lane assembly, tiles and strip](../02_Student/Printouts/W05_Delivery_Strip_Full_Size_Field.pdf) |
| `python scripts/build_w04_w05_setup_checklists.py` | [Week 5 mentor checklist](../01_Instructor/Class_Preparation/W05_sensor_mission_Setup_Checklist.pdf) and [Week 4 mentor checklist](../01_Instructor/Class_Preparation/W04_cone_rematch_Setup_Checklist.pdf) |
| `python scripts/build_w04_w05_print_packets.py` | [Week 5 class packet](../02_Student/Printouts/W05_Class_Print_Packet.pdf) and [Week 4 class packet](../02_Student/Printouts/W04_Class_Print_Packet.pdf) |
| `python scripts/build_w06_lift_prints.py` | [Week 6 class packet](../02_Student/Printouts/W06_Class_Print_Packet.pdf), [lane and strip](../02_Student/Printouts/W06_Lift_Full_Size_Field.pdf), [checklist](../01_Instructor/Class_Preparation/W06_lift_Checklist.pdf), [team sheet](../02_Student/Printouts/W06_lift_Team_Sheet.pdf) and [sketch card](../02_Student/Printouts/W06_lift_Build_Card.pdf) |

The Week 6 generator uses the Week 5 print-ready tiles and strip at their original size. Regenerate the Week 5 field before building either packet when its layout changes. Run `python scripts/check_lesson_materials.py`, `python scripts/sync_documents.py --check` and `python scripts/check_reading_copies.py` after reviewing and recording updated outputs.

For the Week 6 SPIKE projects, run `python scripts/build_w06_crane_starter.py` after editing the [complete mentor program](../04_Python/W06_crane.py). It regenerates the self-contained [student starter](../04_Python/W06_crane_starter.py) with the line-and-drop recipe left open.

## Weeks 7 and 8

Run `python scripts/build_w07_gyro_starter.py` after editing the [mentor project](../04_Python/W07_gyro.py).
Run `python scripts/build_w07_gyro_prints.py` for the [gyro guide](../02_Student/Printouts/W07_gyro_Build_Guide.pdf), [mat](../02_Student/Printouts/W07_gyro_Angle_Mat.pdf) and [Week 7 packet](../02_Student/Printouts/W07_Class_Print_Packet.pdf).

Run `python scripts/build_w08_color_race_starter.py` after editing [Week 8 mentor code](../04_Python/W08_color_race.py). Run `python scripts/build_w08_color_race_prints.py` for [field A](../02_Student/Printouts/W08_Color_Race_Field_A.pdf), [field B](../02_Student/Printouts/W08_Color_Race_Field_B.pdf) and the [Week 8 packet](../02_Student/Printouts/W08_Class_Print_Packet.pdf).
