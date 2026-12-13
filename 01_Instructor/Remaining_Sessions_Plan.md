# Plan for sessions 2 through 8

Alex reported that the October 27 first session went very well, the children stayed engaged, the group seemed more advanced than expected, and the activities fitted the hour. Keep the eight-session sequence and successful rotation schedule. Offer more reasoning and code ownership as teams become ready; do not make longer programs the measure of progress.

After Week 3, teach the cone rematch in Week 4 and the wall demonstration and floor-marker activity in Week 5. In Week 6, use gear ratios and a Python function to lift a cube while driving. Teach named drawing patterns and command dictionaries with the plotter in Week 7. Showcase the saved drawings in Week 8.

## The remaining sequence

Each linked notes document supplies the teaching script, questions, expected reasoning, robot procedure, rotation schedule and troubleshooting. Its matching PPTX has embedded speaker notes for rehearsal. The [main materials table](../README.md#weekly-materials) links every slide deck, team sheet, build card, checklist and program.

| Session | Robot and Python work | Hands-on build and test | Optional stretch after the core works |
|---|---|---|---|
| [2 Delivery](Speaker_Notes/W02_delivery_Speaker_Notes.md) | Change `travel`, measure 180 and 360 wheel degrees, estimate a 40 cm delivery | Removable cargo tray; add a rail and compare a gentle tilt | Repeat one command three times and describe the spread. Predict the next value before a mentor suggests one. Keep speed fixed for the main comparison. |
| [3 Dance](Speaker_Notes/W03_dance_Speaker_Notes.md) | Trace a counted loop and change its repeated actions | Attach a cone pusher to the base; guide the upright cone during the dance moves and turns, improve one feature and retest | Write a short routine with two or three commands inside the loop. Add a signal outside it and explain why it appears once. Keep 2–3 repeats. |
| [4 Cone rematch](Speaker_Notes/W04_cone_rematch_Speaker_Notes.md) | Diagnose a miss and tune one drive or turn value in the Week 3 loop | Test a low centered pusher and get one cone home | Add the diagonal second approach, then the third cone |
| [5 Delivery strip](Speaker_Notes/W05_marker_Speaker_Notes.md) | Watch a distance demo, measure reflection and run a 25 cm baseline | Build a tipping tray, fit it during the retest and unload a cube after the robot stops | Add a side lever and shallow ramp to unload the cube automatically at the strip |
| [6 Classroom crane](Class_Preparation/W06_Crane_Guide.md) | Use the student starter to predict the motor angle and write the black-line decision. | Sketch two touchdown releases, build one and hand-test it. | Run the completed student program with and without the strip. Lower after a confirmed stop. |
| [7 Plotter](Speaker_Notes/W07_plotter_Speaker_Notes.md) | Look up a named command sequence and map draw and gap to functions | Build a removable marker holder and a V-shim for HB pencil | Draw SOS, name a new pattern or compare a pencil run on scrap |
| [8 Showcase](Speaker_Notes/W08_showcase_Speaker_Notes.md) | Reopen a saved plotter project and explain a dictionary choice and result | Refit the tested tool and show the holder and saved drawing | Explain what you would test next |

## Use readiness to choose the stretch

During coached work, look for all three children being able to predict the next action, make or explain one change, and reset with help. Offer one stretch to a team that has completed its core test. If only the most confident child understands, rotate the driver and ask another child to explain before adding complexity. Students may type more of their recipe, but the complete starter and tested support functions remain available. No opening ability quiz or public ranking of programming skill is needed.

The existing progression already grows from a named value to loops, conditions, sensor feedback and a function. Four to eight meaningful lines can be appropriate when children understand them; copying more lines is not an extra learning objective. Keep mentors' explanations inside the 10–14 minute code/prediction slot and coach further at the stations.

## Preserve the hour

For sessions 2–5, use the standard rotations. In Week 7, teams switch at minute 25 after a 15-minute rotation. The second rotation ends at 40, then each pair gets five minutes of integration. In Week 6, use two 15-minute station turns at 14–29 and 29–44. The final paired runs are 44–47 for T1/T3 and 47–50 for T2/T4. Reflect at 50–54 and save and reset at 54–60.

Week 8 keeps its separate schedule: 0–7 individual final check; 7–12 briefing; 12–24 two rehearsal turns; 24–28 setup; 28–44 four four-minute demonstrations; 44–50 celebration; 50–54 reflection; 54–60 packing. Retain the final check on concepts taught in Weeks 1–6. There was no opening concept baseline, so it cannot establish pre/post learning gains.

## Instructor practice before each session

1. The lead opens that week's checklist and assigns two robot mentors, two build mentors and any floaters. Each mentor reads the separate notes; robot mentors practice using Presenter View or read the Markdown alongside the PDF slides.
2. Rehearse the complete program on **both actual bases** with that week's floor, attachments and sensor positions. Check the correct hub and A/B motor wiring. Record outcomes in [SESSION_PREP.md](../SESSION_PREP.md). First-session success is not evidence that later sensors or plotter settings have passed.
3. Build two mentor samples and four equal team packs. Complete the build card with the allocated parts, then hand-test the sample and check a quick swap onto the stopped base. Use card/tape if spare LEGO is insufficient; never borrow structural parts from a teaching base.
4. Do a 15-minute teach-back after hardware preparation: 4 minutes for the demo/code explanation, 6 for one mini robot/build rotation, 3 for a likely failure and recovery, 2 for saving and resetting. A second mentor acts as a learner and asks a question. This supplements, rather than replaces, the physical rehearsal.
5. Practice one misconception: wheel degrees versus centimeters (2), indentation (3), wheel rotation versus robot heading (4), sensor reading versus program decision (5), function name versus actual payload success (6), dictionary key versus value (7), or explaining a failed demo honestly (8).
6. Download the slides, complete program and references; print the checklist quantities. Save four separate team programs. Use team IDs and keep completed child records outside the public repository.

## Robot plotter and showcase

Use the [Week 7 packet](../02_Student/Printouts/W07_Class_Print_Packet.pdf), [build and calibration guide](Class_Preparation/W07_plotter_Build_Guide.md), [starter](../04_Python/W07_plotter_starter.py), and [mentor code](../04_Python/W07_plotter.py). Use the marker to qualify both kits before class. Make the pencil adapter as a build task, with a live pencil run as a stretch. Both kits drive on A/B and use E for the tool. Keep the large motor sideways.

Use the [Week 8 packet](../02_Student/Printouts/W08_Class_Print_Packet.pdf) and reuse both Week 7 mats. Open each team's saved project with its own calibration, holder and tool. The four-minute slot gives 45 seconds to explain, 75 seconds to draw and report, one minute to answer a question and one minute to reset. Use a saved drawing when the live run is unavailable.

## What is prepared and what still needs rehearsal

The repository has complete sets for sessions 2–8. Check embedded-note agreement with `python scripts/check_lesson_materials.py`. Keep actual dates, sensor and plotter results and room fit open until confirmed on site.
