# Week 6 classroom crane checklist

Print the [20-page class packet](../../02_Student/Printouts/W06_Class_Print_Packet.pdf) once on US Letter at Actual Size, single-sided with automatic orientation. Page 2 explains setup. Pages 3–6 and 7–10 are the two lane and strip sets, 11–15 are team sheets, 16–19 are build cards, and 20 is attendance.

- [ ] Prepare the assembled 12T/36T crane, two lanes and four platform blanks with foam cubes. With one powered crane, use the other lane for hand-lowering trials.
- [ ] Check both boom arms and yellow rail supports. Trace ports A and B to the left and right wheels, E to the large winch motor, and F to the downward color sensor.
- [ ] Rehearse and demonstrate with the [completed mentor program](../../04_Python/W06_crane.py). On the tested crane, −1 winds in/up and +1 pays out/down. The bench lift was stable at 800 motor degrees per second. The project uses 120 wheel degrees per second for drive.
- [ ] Set `LIFT_MM` and `DROP_MM` separately. Start with a short bench move. Confirm the winding rate, lift and payout limits on the actual kit.
- [ ] Check reflection readings on the lane and strip. Verify a bounded route with the strip present, then with it removed. On a miss the robot should stop with the tray up.
- [ ] Rehearse `deliver` empty before adding the cube. Mark the bay at the platform’s exit. Confirm touchdown and practice supporting and resetting the platform.
- [ ] Give each team the [student starter](../../04_Python/W06_crane_starter.py) in its own SPIKE project. Copy the tested kit settings. Leave it in `predict` with `LIFT_MM = 0` for the platform at carrying height.
- [ ] Have students run `route` with the strip present and removed, then write `student_delivery`. Review their recipe before supervising both empty `deliver` tests. Restore the strip and try the cube after both pass. Use the [slides](../../03_Presentations/W06_lift.pptx) and [speaker notes](../Speaker_Notes/W06_lift_Speaker_Notes.md) for the rotation.
- [ ] For the tabletop extension, mark the black line before a fixed wheel stop. Measure the platform-to-floor drop and rehearse it empty within the verified thread travel.

| Kit | Thread mm/turn | Reflection threshold | Step limit | Raise limit | Payout limit | Extra payout |
| --- | --- | --- | --- | --- | --- | --- |
| A | | | | | | |
| B | | | | | | |

[Crane guide and remaining assembly measurements](W06_Crane_Guide.md) · [One-page printable checklist](W06_lift_Checklist.pdf)
