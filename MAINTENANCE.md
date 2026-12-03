# Maintenance rules and backlog

Updated December 3, 2026. This file tracks repository maintenance and reusable update rules. Equipment results, session delivery, kit shortages, and personal-part loans belong in [SESSION_PREP.md](SESSION_PREP.md); do not maintain competing copies of those checklists here.

## Week 4 and 5 class sequence

Use the six-slide `W04_cone_rematch` and `W05_marker` decks with their matching speaker-note DOCX sources. Re-export the slide PDFs, keep all six notes sections plus setup embedded in each PPTX, synchronize the Markdown companions, and verify the print sizes and field references against the two tiled field PDFs. Use `W05_distance_demo.py` for the Week 5 wall demonstration.

The active lessons are the cone rematch and sensor mission guides in `01_Instructor/Class_Preparation/`. Regenerate both printouts with `python scripts/build_w04_w05_mission_prints.py` (ReportLab). The rematch field geometry reads the Week 4 Python starter route. Review all four pages before recording the PDF hashes.

Run `python scripts/build_w04_full_size_field.py` to export the full-size 60 × 60 cm field from the same geometry. Review the assembly guide and all nine 20 cm squares, then verify the joins before recording its PDF hash.

Run `python scripts/build_w05_full_size_field.py` to export the Week 5 lane and separate movable strip. Verify the three 24 × 20 cm tiles, the 24 × 6 cm strip, and the blank center of the joined lane before recording its PDF hash.

Run `python scripts/build_w04_w05_setup_checklists.py` with ReportLab to export the one-page setup checklists. Check the print counts and robot rehearsals against the current guides, then review the layout before recording the hashes.

Run `python scripts/build_w04_w05_print_packets.py` with ReportLab and pypdf to assemble the 28-page Week 4 and 16-page Week 5 class packets. Each begins with the mentor checklist and one assembly guide, followed by two sets of full-size field sheets, five team sheets and attendance. Week 4 ends with two cone-template pages. Check page order and dimensions against the source PDFs before recording the hashes.

Week 5 uses the preassembled fields for both groups. Keep the tipping tray and optional side-ramp trigger aligned across the workbook, mentor guide, slides, notes, mission card and setup checklist. The reusable dark strip still belongs to the sensor program and carries forward into Week 6.

## Week 6 rescue field and print packet

Run `python scripts/build_w06_rescue_prints.py` with ReportLab and pypdf to build the field, the one-page checklist and the 22-page packet. The field includes the unchanged Week 5 lane tiles and dark strip. Check the six-page field set, the movable start and bay tabs, the one-page checklist and the packet's two complete fields before recording the hashes.

The six-slide `W06_rescue` deck shows cube-start and bay-tab placement on slide 2. Keep the deck and embedded notes aligned with the current packet order, the standalone field and the existing marker code. Edit the notes DOCX first and synchronize its Markdown copy.

## Week 6 geared-lift prototype

Run `python scripts/build_w06_geared_lift_instructions.py` with ReportLab to generate the six Letter pages. Check the bill of materials against the frame, guide, tray, pulley and practice stand assembly steps. Confirm the gear positions and upward travel agree with the student swap instructions. Review all pages and record the PDF hash after export. Use the per-kit bench results in the preparation tracker when drafting the drive-and-lift program and lesson revisions.

## Week 7 timed delivery course and packet

Run `python scripts/build_w07_speed_prints.py` to generate the full-size course, mentor checklist and 44-page packet. The 16 Letter tiles make a 50 × 160 cm course with a 60 cm timed section and 90 cm runout. Verify the tile joins and timing lines, then verify both course sets and the five team sheets in the packet before recording hashes.

The six-slide `W07_speed_trial` deck teaches course setup and calibration on slide 2 and stopwatch timing on slide 3. Keep the embedded notes, DOCX source, slide PDF and program behavior aligned with the print packet.

## Week 8 timed showcase packet

Run `python scripts/build_w08_showcase_prints.py` with ReportLab and pypdf. It generates the one-page Week 8 checklist, one-page timed showcase team sheet and 58-page packet. Verify both Week 7 tile sets, five team sheets, four build cards, 14 final checks and attendance. Week 8 slide 4 and the speaker notes carry the four-minute schedule.

## Workbook and daily printouts

Keep the current Week 4–8 lessons in the workbook, instructor guide, proposal and weekly indexes. The student workbook's page 8 is the rescue team sheet and page 11 is the final concept check. Re-extract those pages after an edit and rebuild the Weeks 6 and 8 class packets. Keep the Week 5 marker question and the corresponding instructor key in agreement.

## Week 3 cone pusher revision

Run `python scripts/build_w03_dance_field.py` with ReportLab to regenerate the field for the original Week 3 program. Check the playfield and movable markers at actual size, and verify the PDF sequence still matches the original class program.

Run `python scripts/build_w03_pusher_picture.py` with ReportLab and Pillow to regenerate the pusher assembly picture. Review the mounting details before recording its hash.

Generate the four-cone US Letter pattern with python scripts/build_cone_template.py (ReportLab). Review the page before recording its hash.

November 11 clarification: the pusher stays attached and guides the cone throughout the dance loop, including turns. Removed the separate straight-push exercise and target-zone rule. Preserve seven slides, the dedicated build/mounting instructions and the unchanged one-hour schedule. Keep notes, workbook, code, build card and checklist aligned. Run scripts/build_w03_handouts.py to regenerate the two one-page PDFs, review them and record their hashes. Physical rehearsal remains in SESSION_PREP.md.

## Week 2 motion revision

Week 2 now has 15 slides and matching DOCX/Markdown/embedded notes. The approved motor artwork and provenance are in `03_Presentations/Assets/`. Preserve the navy/teal slide style and one-hour rotation schedule. `scripts/check_lesson_materials.py` expects 15 Week 2 slides, seven Week 3 slides and six in other lessons. Use `scripts/build_w02_handouts.py` to typeset the one-page wheel reference and two-page checklist and assemble the 14-page class packet after regenerating the workbook's Week 2 sheet. Packet order: 5 team sheets, 4 build cards, 4 wheel cards and 1 attendance sheet. Review changes before recording export hashes. Week 2 notes also have a printable PDF companion.

November 9 review adopted the student-instructor recap, concrete rolling-before-formula order, explicit units/circumference labels, half-turn inference and formula beside code. Retained the unit-conversion reminder and corrected duplicated degree notation. Added dedicated programming/build slides plus optional book parking, with matching notes, build card and checklist. Google Slides remains unchanged.

## Document ownership and synchronization

The four core curriculum DOCX files and eight class speaker-note DOCX files are the editorial sources. See the [speaker-note index](01_Instructor/Speaker_Notes/README.md) for the additional eight DOCX/Markdown pairs. Their same-name `.md` companions are generated reading copies for GitHub. The body text, headings, tables, source links, and code are preserved; Word retains print layout, pagination, headers/footers, and physical writing-space height.

| Editorial source | GitHub reading copy |
|---|---|
| [Program proposal DOCX](00_Start_Here/Program_Proposal_and_Resources.docx) | [Program proposal Markdown](00_Start_Here/Program_Proposal_and_Resources.md) |
| [Instructor guide DOCX](01_Instructor/Instructor_and_Mentor_Guide.docx) | [Instructor guide Markdown](01_Instructor/Instructor_and_Mentor_Guide.md) |
| [Student workbook DOCX](02_Student/Student_Workbook.docx) | [Student workbook Markdown](02_Student/Student_Workbook.md) |
| [Evaluation forms DOCX](05_Evaluation/Evaluation_and_Partner_Forms.docx) | [Evaluation forms Markdown](05_Evaluation/Evaluation_and_Partner_Forms.md) |

Do not manually edit only a generated Markdown copy. Apply the content change to its DOCX source, preserve/review the Word layout, and regenerate. A user may draft a correction in Markdown; the assistant must carry that correction into the DOCX before regenerating. This is a controlled one-way generation workflow, not a bidirectional converter.

Standalone Markdown such as trainer plans, context, backlog, and this file is independently authored. Do not create unnecessary Word copies of it.

From the repository root, with Python 3.10 or later:

```sh
python scripts/sync_documents.py --write
python scripts/sync_documents.py --check
python scripts/check_reading_copies.py --check
python -m unittest discover -s tests -v
```

The converter uses only the Python standard library and needs no Word installation. It discovers DOCX files outside hidden/build directories, preserves the source content in reading order, and records a source hash in each mirror. It refuses to overwrite independently authored Markdown and reports orphan mirrors when a DOCX disappears. It stops on unsupported content such as images, tracked changes, footnotes, fields, or merged/nested tables; extend and review the converter before introducing those features. Do not remove a content guard just to make a check pass.

The [Document sync workflow](.github/workflows/document-sync.yml) runs tests and `--check` on pushes and pull requests. It reports drift; it does not silently rewrite or push files. The normal update task is responsible for regeneration and committing both formats. No background local-folder synchronization is configured.

## PDF and other reading copies

Week 7 timed delivery has matching DOCX/Markdown notes, a six-slide PowerPoint with embedded notes, a slide PDF, a Python program and a class packet. Run `python scripts/build_speed_handouts.py` to typeset the build card, trial sheet and checklist. The full calibration procedure is in the Markdown checklist and notes. The material checker verifies all eight lesson sets and compares the embedded notes with their Word sources.

The October 27 first-session readiness guide is authored in `01_Instructor/Class_Preparation/W01_Readiness_Guide.md`. Run `python scripts/build_w01_readiness.py` (reportlab/pypdf required) to typeset its four-page PDF and assemble `02_Student/Printouts/W01_Class_Print_Packet.pdf` from the five original handouts at the recorded quantities. The packet has 16 pages and is printed once, single-sided. Review the four guide pages and all six unique packet pages, verify the packet sequence, then record both outputs in the export manifest. These two PDFs supplement the original 43 exports below.

The root README is the GitHub reading index. PDFs preserve page/slide layout; Markdown provides searchable text. Editable DOCX/PPTX files remain available. The 43 new PDFs include four core documents, ten decks, eight team sheets, eight build cards, eight packing checklists, the final check, attendance, role cards and the hub guide. The official LEGO build PDF is an external reference and is not regenerated.

Source ownership and regeneration:

- Core PDFs: export the matching DOCX to PDF with Word or the available document renderer; inspect every page.
- Deck PDFs: export the matching PPTX as slides, with one slide per page. The current PDFs contain the reviewed slide images at 1280 × 720, preserving layout. Use the Markdown speaker notes for text and the PPTX for Presenter View. When notes change, update the corresponding embedded PPTX notes from all slide sections in the speaker-note DOCX (15 for Week 2, seven for Week 3, six for other lessons). Keep both Week 1 PPTX filenames identical.
- Team sheets and final checks: extract the matching pages from the newly exported workbook PDF. Attendance comes from the evaluation-forms PDF. Locate pages by heading, rather than assuming old page numbers still apply. The former baseline page is now a welcoming introduction on page 2, with no questions or ratings. Weeks 1–8 remain on pages 3–10, final check on page 11; attendance is evaluation page 2.
- Build cards and packing checklists: edit their same-name Markdown sources, then typeset/re-export the affected PDFs. Check quantities against the reusable kit. Packing PDFs are compact one-page summaries; the Markdown includes the complete preparation and closeout steps.
- Role cards: use `01_Instructor/Grouping_and_Roles.md`; preserve two pages, three cards per page. Hub guide: use its Markdown source and the supplied reference image.
- Code guide, research sources, station-card index and hub guide: their Markdown files are the maintained sources. Week 1 notes use the same DOCX/Markdown workflow as the other weeks. Duplicate HTML versions were retired after their content was preserved in Markdown/PDF.

[`scripts/reading_copies.json`](scripts/reading_copies.json) records the reviewed source/output hashes. The standard-library checker detects changed or missing files, including embedded-note dependencies; it cannot prove semantic agreement or visual quality. Text hashes normalize Windows line endings. Regeneration is a normal authoring task using available tools; private `.build` scripts are not required on another computer.

After regenerating and reviewing an output, record that specific repository-relative path, for example:

```sh
python scripts/check_reading_copies.py --record 03_Presentations/W01_signal.pdf
python scripts/check_reading_copies.py --check
```

Pass multiple output paths when several reviewed copies changed. Do not record hashes merely to hide stale exports. Add source/output mappings to the manifest for new companions. CI checks both the DOCX/Markdown pairs and this manifest without modifying files.

## Preparation record maintenance

[SESSION_PREP.md](SESSION_PREP.md) is the sole preparation record. Follow [CHECKLIST_INSTRUCTIONS.md](CHECKLIST_INSTRUCTIONS.md) to edit checkboxes and evidence directly on GitHub or in an optional local checkout. Preserve actual results and leave unreported work unchecked. The former local HTML editor, JavaScript helper and its tests have been retired. Teaching PCs need the class files and appropriate LEGO software, not Git or a clone.

## Completion checklist for each update

- [ ] Read the latest project context and operational tracker; distinguish reported results from planned checks.
- [ ] Make the requested change in the correct source; preserve other people’s edits.
- [ ] Update directly affected notes, programs, task cards, and links.
- [ ] If DOCX changed, render/review it with the available document tools, regenerate Markdown, and check the pair.
- [ ] If presentation content or notes changed, keep the slide-by-slide companion aligned and inspect the final deck.
- [ ] Refresh affected PDF/Markdown copies, review them, and record only the reviewed exports in the reading-copy manifest.
- [ ] Run the relevant checks. Converter changes require the unit tests; physical robot changes require an actual reported bench test before being called verified.
- [ ] Update `SESSION_PREP.md`, this backlog, or `PROJECT_CONTEXT.md` where the new facts belong.
- [ ] Review `git status` and the diff, commit the scoped changes, push to the existing remote, and verify the received commit.
- [ ] If synchronization fails, report the actual blocker and what is still only local. Do not claim the GitHub copy is current.

## Skills and tools for future assistants

- Repository skill: [.agents/skills/ymca-spike-maintenance/SKILL.md](.agents/skills/ymca-spike-maintenance/SKILL.md). Use for curriculum, first-session preparation, trainer plans, and document-pair maintenance.
- Persistent repository instructions: [AGENTS.md](AGENTS.md).
- Portable handoff and new-chat prompt: [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) and [CONTINUE_HERE.md](CONTINUE_HERE.md).
- Use the current environment’s document skill for DOCX layout edits, presentation skill for PPTX, and PDF skill when inspecting or changing build references. Resolve tools/runtime paths on the current machine. The repository does not copy the user’s installed plugins or their credentials.
- No special plugin is needed to read the Markdown or run the sync checker. Editing Word/PowerPoint layouts requires appropriate tools; do not claim visual review if none is available.

## Established rules worth preserving

- Keep the accepted eight-week, one-hour beginner program. Confirmed enrollment is 12 children in grades 5–6: four teams of three, two kits, four laptops and 4–6 student instructors plus an adult lead.
- Preassemble both SPIKE driving bases before Week 1. Use left motor A/right B, auxiliary motor unplugged, and add distance C/color D later.
- Keep Week 1 simple: one letter, wait, short move, predict, test, explain. Teach wheel degrees accurately and keep students inside the recipe area.
- R3PTAR is a separate autonomous demo. Remote driving alone does not meet Alex’s requirement. Its behavior and current readiness are in the context/tracker.
- Student trainers need both operating and teaching practice. A completed build is not proof that a kit or trainer is ready.
- Never invent attendance, successful tests, learning gains, photos, quotes, or outreach outcomes. Use approved records and report what actually happened.
- The user wants everything produced for this project synced to the repository and explicitly authorized public read access on October 25. Public visibility is verified. Omit credentials, identifiable family records, private build caches, and redundant ZIPs.

## Maintenance backlog

### Implemented

- [x] Recorded Alex's successful first-session report and preserved the one-hour sequence. Added a remaining-sessions plan with mentor practice and optional stretches.
- [x] Published the Week 7 timed delivery slides and notes, cradle build, trial record, calibration checklist and program. The Week 8 handoff uses saved timed delivery projects. Physical speed rehearsal remains open in SESSION_PREP.md.
- [x] Added a portable check for complete lesson sets and embedded-note agreement, plus offline tests for the speed program's configuration guards and stopping behavior.

- [x] Reconcile all eight classes with 12 learners, three rotating jobs, weekly hands-on builds, four laptops and 4–6 student instructors.
- [x] Merge the old code/prediction slides, add hub-light guidance and final reflection prompts, and align embedded/companion notes.
- [x] Add per-session print-and-bring checklists with quantities, reusable supplies and individual one-page printouts.
- [x] Add GitHub-readable PDFs, Markdown companions for previous HTML-only references, and source/export drift checks.
- [x] Make the repository public for reading at Alex’s request.
- [x] Add separate detailed DOCX/Markdown speaker notes for each of eight classes.
- [x] Replace the former local HTML checklist workflow with direct Markdown editing on GitHub; preserve all preparation records.

- [x] Add Markdown mirrors of all four core DOCX files.
- [x] Add a deterministic generator and a non-writing drift check.
- [x] Add tests for content preservation, stale edits, missing sources, and unsupported content.
- [x] Add the GitHub Document sync workflow.
- [x] Add persistent AI instructions, project context, a repository skill, and a continuation prompt.
- [x] Link GitHub reading copies from the repository entry points and trainer documents.

### Pending when new facts or work require them

- [ ] Reconcile the historical proposal calendar with confirmed session dates. Do not invent dates.
- [ ] Incorporate detailed workshop/hardware results when supplied; the October 27 first-session teaching feedback is recorded. Preserve blank master forms.
- [ ] If the revised Week 1 notes change again, update the embedded PowerPoint notes and DOCX/Markdown companion together.
- [ ] Promote additional build/rehearsal scripts into portable, tracked tooling only when regeneration or further code testing requires them. The old local `.build` directory is not a dependency for this sync workflow.
- [ ] After any source rename/deletion, review and remove or rename its generated mirror and repair incoming links; the checker intentionally does not delete content automatically.

## Change record

| Date | Change |
|---|---|
| 2026-10-27 | After successful first-class feedback, retained pacing and added sessions 2–8 preparation guidance plus an optional timed delivery lesson with build/program comparisons and a Week 8 handoff. |
| 2026-10-27 | Removed the opening baseline at Alex's request; prior experience was already asked about. Revised welcome, packet (16 sheets), guide, workbook, notes and evaluation language. |
| 2026-10-27 | Added complete first-session readiness guide and exact-quantity print packet, with portable PDF generation and source mapping. Updated first-class date and reported EV3 download/movement; unreported physical tests remain open. |
| 2026-10-26 | Added R3PTAR wiring, installed-program location and click-by-click USB/first-run instructions; recorded reported assembly separately from unverified operation. |
| 2026-10-25 | Retired seven redundant/local HTML pages and the checkbox-editor helper; preserved useful content in Markdown/PDF, made code/research Markdown authoritative, and clarified that classroom PCs need no repository clone. |
| 2026-10-25 | Applied instructor practice feedback across all eight sessions; updated enrollment, roles/builds, hub guidance, reflection prompts, notes and blank forms; added browser/print copies, quantified packing lists and export checks; made the repository public as requested. |
| 2026-10-25 | Added DOCX/Markdown synchronization, maintenance rules, backlog, and the portable AI continuation package. DOCX source content and layout were not changed by this conversion. |
