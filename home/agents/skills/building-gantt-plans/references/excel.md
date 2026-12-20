# Excel Plan

Contents:

-
  1. Sheets, in order
-
  2. Plan sheet, and 2a. its per-entity options
-
  3. Changes sheet
-
  4. Formulas
-
  5. Verify, and 5a. consistency scan
-
  6. Working in a file the user edits
-
  7. Reply

How the schedule model is built as a workbook. Tooling: `xlsxwriter` (`uv run --with xlsxwriter`) to write, `openpyxl` to verify.

## 1. Sheets, in order

| Sheet          | Purpose                                                                                |
| -------------- | -------------------------------------------------------------------------------------- |
| Overview       | Key boxes, resources, optional phases, global assumptions. Opens first.                |
| Plan           | Gantt and task table in one sheet.                                                     |
| Holidays & WFH | Working-day calendar with marks H (holiday), L (leave), W (work from home) per person. |
| Changes        | Version history of the plan. Last.                                                     |

Column A and row 1 are empty on every sheet; content starts at B2. Tab colours: Overview slate, plan green, holidays amber, Changes grey.

## 2. Plan sheet

1. **Columns:** Phase / Task, Assigned To, Days, Phase day (hidden), Start day, End day, Start date, End date, the timeline, a narrow gap, then Type, Activity, Estimate (h), Description, Assumptions / Comments.
2. **Rows above the header:** legend row, one availability row per person, then the three header rows of the daily timeline: week number (`Week N`, relative to the plan, from 1, in the first cell of each week with centre-across), weekday in three letters, date (month added on the first column of each month). The bottom header row also holds the column labels. The upper two rows carry the header fill across the table.
3. **Timeline:** one column per working day, Monday to Friday, about 6 wide. Every week has a box: a left edge on its first column, a right edge on its last, a top edge on the first availability row, and the top edge of a closing row under the last plan row as the bottom edge. Write a blank cell with the box format in every timeline cell of every row (header, availability, phase, task), because an empty cell has no border. Only the weekday and date header cells carry a light line between days. On plan rows the day lines come from the bar conditional formats: three per bar row (first day of a week: dark left edge, white right; days 2 to 4: white both sides; last day: white left, dark right edge). The availability-row marks and the holiday plan column use the same three-variant, four-sided formats as the bars: white lines between days and rows (the holiday column draws the same lines as the other cells, not lines in its own colour). Edge rows need their own range, because a conditional border on the shared edge hides the cell's own border: the first availability row's marks take the dark top edge of the Week boxes, the last availability row's marks and blank cells take the header line colour on their bottom (where the Week row starts, so the marks do not leave a white gap above the header), and the last plan row's bars, holiday cells and blank cells take the dark bottom edge (the Closing row's top edge). Set all four sides in each bar format, white top and bottom included: a side left out of a conditional format is written as an empty element and clears the cell's own border, which hides the dark week edge under bars. The week-number, weekday and date header cells also have a top and bottom line in the header line colour; the cell format has white lines above and below to separate rows. The holiday column highlight is conditional formats on the plan rows only (not the header rows), in three variants for the box sides, with the formula `COUNTIF(<availability cells of the column>,"H")=<number of people>`, added before the bar formats so that it takes priority over them. The member's initials sit only in the first cell of the continuous bar (the task's first-day cell); the other cells of the bar stay empty. The clash outline is a red border and may cover the box edge on that cell. The third header row moves the first task row down by one.
4. **Outline:** phase rows at level 0, tasks at level 1, so the outline buttons collapse to phases.
5. **Type** is a dropdown (Epic, Feature, User Story, Task). **Estimate** reads the owner's hours per day from the Overview.
6. **Freeze panes** below the header and after Assigned To. Landscape, one page wide, zoom 120%, gridlines hidden.
7. **Holidays sheet:** a grid of person rows by working-day columns, mark dropdowns, a day count. Dates come from the start date on the Overview, never typed on the Holidays sheet.

## 2a. Options added for Calculo (per entity, absent means the old layout)

1. **`subitems`:** `{(phase, task): [name or (name, description)]}` checklist rows under a task: no days or hours, they show the task's owner and dates. A row may be `(name, description, who, hours)`: it then has its own owner and hours (Days = hours / the owner's hours a day, an input) and counts in that person's planned hours. The task above it is a summary: its owner text is free (for example `Mohan, Vignesh`, with the same text in `initials` so the bar shows `MO VI`), its Days are the elapsed time, and its Estimate (h) is the sum of the rows, so nothing is counted twice.
2. **`risk`:** `{(phase, task): (fraction, comment)}` adds Risk % (input, percent) and Risk comment (input) columns before Description. Every task row gets the input cells, blank unless set.
3. **`opt_on`, `opt_task_days`:** optional phases On by default (give days in `phase_days` and task days in `edits`) and a formula override for an optional task.
4. **Short tasks:** an hour is a fraction of the owner's day (1 h at 6 h a day is 1/6); the Days cell shows it as a fraction (`# ??/??`, so 1/6 and 1/12) and the estimate shows the hours. It still occupies one day of the timeline.
5. **`ids`:** a task ID column (header ID) in column B, left of Phase / Task, on every plan row: `1` for a phase, `1.6` for a task, `1.6.1` for a sub task, in sheet order, as text. **Column A stays padding on every sheet:** a new column goes after A and the columns to its right shift, so build the formulas from column variables, never letters. The IDs carry no prefix; do not add one (the old `P` meant Phase and confused the reader).
6. **`deps`** (needs `ids`): `{(phase, task): predecessor task}` by name in the entity, and `{(phase, None): predecessor phase}` for a phase that does not follow the previous one. The sheet shows IDs. Depends on is a yellow text input of the predecessor's ID (a dropdown of the IDs above in the phase for tasks); Depends on task next to it is a formula showing that name ("ID not found" for a wrong ID). Every phase in the chain shows its predecessor phase's ID (the previous phase). A task starts at the later of its own Phase day and the predecessor's start plus its days rounded up (the same day when the predecessor takes under a day); a phase starts the day after its predecessor ends. Phase and task lookups stop above the row, so nothing is circular. The red "task runs past the phase" check compares end days. Without `deps` a task's start is its Phase day offset.
7. **Sub task names use normal casing** (Aged WIP, Employee history), not table or file names; the description says what each is.
8. **`est_left`:** Estimate (h) sits in the left block between Assigned To and Days (it is the formula days x the owner's hours), so the hours read beside the person. The right-hand block starts at Type.
9. **`legend`:** a Legend block on the Overview under Global assumptions: a sample cell and a line for each style (input, calculated, phase colours with the phases in each, task bar, sub task, H, L, W, clash outline, red Days cell). Add a line when a new style is added.
10. **`oversight`:** `{(phase, task): (oversight, watch and learn)}` adds two input columns after Assigned To in the left block: Oversight (the person who oversees the task) and Watch and learn (the person who watches it to learn how it is done). Yellow input cells with blue text and a dropdown of the resource names; blank unless set. They count in no hours and move no dates, and the owner's tasks still carry the time. The Overview input legend line names them and a Global assumptions sentence explains them. Check that the overseer and the learner are not on leave or holiday on the task days. Every column to their right moves: build formulas from the column variables (`LEFT` counts the columns added to the left block).
11. **`deps_left`** (needs `deps`): Depends on and Depends on task sit in the left block, after Assigned To (and after Oversight and Watch and learn when set), instead of after the timeline. The left block gets wider, so the timeline starts further right.
12. **`add_before`:** `[(phase, task before, (phase, task, days, phase_day, who, description))]` inserts a task directly before another task of the phase (`add_tasks` adds after the last task, `add_first` before the first; `add_first` puts each row at the front, so list the rows in reverse order, and `add_before` cannot name a task that `add_first` adds, because `add_before` runs first). IDs follow the sheet order, so every later ID in the phase moves. A checklist (`subitems`) under a new task needs names that differ from the checklist of its neighbour in the same phase ("Copy <tool>" beside "<tool>"), because the ID lookup is by phase and name.
13. **`hol_weeks`:** the weeks the Holidays calendar holds (default 14, 70 working days). Raise it for a longer plan; the build stops with "grow HOL_WEEKS" otherwise.
14. **`show_today`** (needs `daily`): marks the current day, from `TODAY()`, on a working day only (nothing on a weekend): the weekday and date header cells get a solid violet fill with white bold text, and the column gets a thin violet edge on both sides from the availability rows to the last row (not the Week row). The edge is a border, so see section 4 item 7: a rule with only left and right sides wipes the top and bottom lines of every cell in the column.
15. **Template entity (`TPL` in the Woodward Hale generator):** the latest plan with everything entity-specific removed, for the team to start the next entity from. It keeps the structure (phases, release steps, MDM rounds, dependencies, QA owners, durations) and clears names, source systems (shown as `[Entity]`, `[source system]`, `[employee system]`, `[PMS]`), assumptions, leave, WFH, holidays, extra people, requirements wording and the change log (one `v1` row). Every scoping question starts Open. Build it with `make_plan.py <folder> TPL`, then scan every sheet's text for the source entity's words (names, systems, people); the only allowed mentions are the Changes row and the Global assumptions line that say where the durations came from. Rebuild it whenever a new plan version changes the structure.

## 3. Changes sheet

1. **Purpose:** show what changed between versions of the plan, so a reader can see why dates or hours moved.
2. **Columns:** Version, Date, Changed by, Area (sheet or phase or task), Change, Reason, Impact, End date and Working days (the plan's values after the change). A check cell says whether the newest row matches the live plan, so a stale history shows.
3. **Style:** release-note points, not paragraphs: one short line per change that starts with a verb ("Added a team member's leave: 23, 24 Dec."), a reason only when it is not obvious, and impact in a few words ("+2 days"). Detail belongs in a separate log.
4. **Order:** newest first, one row per change, grouped by version. Version is `v1`, `v2` and so on; the first row is `v1` with "Initial plan".
5. **Overview:** a Version box shows the latest version and its date, read from the first Changes row.
6. **When to add a row:** after the plan is first shared, for every change to a duration, owner, date, task, assumption, optional-phase switch or resource window, including edits the user makes in Excel. Cosmetic changes are not logged.
7. **Source:** a `changes` list in the plan definition in the generator, so a rebuilt workbook keeps the history; a plan without it gets no Changes sheet, so a finalised plan builds as before. In a hand-edited working file, add the row in place.
8. **Version edits:** `edits` ({(phase, task): days, off, who}) and `phase_days` in the plan definition override the standard task rows and phase days for one version, so a re-plan is a small, reviewable block; the end date and days on the Changes rows must match the result.
9. **Allocation windows:** an optional `windows` map in the plan definition ({person: (joins, leaves)}) adds Joins, Leaves and a Window check column to the Overview resources: "Outside window" when a task of that person starts before they join or ends after they leave.
10. **Impact is a number:** take End date and Working days from the built plan, never estimate them.
11. **Renames and detail rows:** optional plan-definition keys. `renames` ({old phase: new phase}) renames a phase in one plan only; `edits` and `phase_days` keep the old name. `subitems` ({(phase, task): [names]}) adds detail rows under a task: no days, hours or bar of their own, they show the task's dates and owner, indented in italics and grouped one level deeper. Use them for a list of what a task covers that needs no time of its own.
12. **Per-entity options (several plans from one generator):** each entity in the generator can set `start`, `resources`, `hours`, `initials`, `wfh`, `leave`, `holidays`, `assumptions`, `pre_setup`, `opt_why`, `theme`, `marks` (the availability text, H L W), `daily` (the daily timeline), `drop` ([(phase, task)]), `add_tasks` ([(phase, task, days, phase_day, who, description)]) and, in `edits`, `name` and `desc` besides `days`, `off`, `who`. Everything an option leaves out keeps the value the finalised plan uses, so adding an entity or an option never changes a finished workbook. A function that applies the entity (`apply_entity`) resets the module globals and derives everything that depends on the number of people: the Overview name and hours ranges, the Holidays grid and name ranges, the optional-phase rows, the first plan row and the header row. Never hard-code those counts.
13. **Calendar source:** holidays, leave and WFH in the plan definition come from the source the user names (schedule model, section 4); put a comment with that source above them.

## 4. Formulas

1. **Cached values:** write every formula with its computed value (`write_formula(..., value)`) so the file shows numbers in viewers that do not calculate.
2. **Inputs:** yellow fill, blue text, with data validation where there is a value set (On/Off, lists, numbers).
3. **Overview references are positional.** Never move Overview rows without updating the formulas and the row asserts in the builder; keep the first task row in one constant.
4. **Conditional formats must not refer to another sheet.** Excel flags the file as corrupt. Compute the value in a cell on the same sheet and point the format at that.
5. **Error markers:** suppress the green triangles with `ignore_errors` (formula_differs, formula_range, empty_cell_reference) over the used range.
6. **Merge format dicts** (`{**defaults, **overrides}`); passing a keyword twice raises `dict() got multiple values`.
7. **A conditional format that sets only some border sides clears the others.** A side left out is written empty and clears the cell's own border, so an edge rule (for example the current-day edge) set over cells that already have lines wipes their top and bottom. Set all four sides. To add an edge over other bordered formats: copy every bordered conditional format in the area with the new left and right sides and the other sides unchanged (same range, criteria `AND(new condition, original)`), add a rule per row that repeats that row's own static top and bottom lines (read them from the format of the row's first cell), and give the new rules the front of the priority list (renumber every rule 1 to n; keep the order of the old ones). Log the calls to `conditional_format` and the props of every format at creation to make the copies; iterate over a snapshot of the log, or the copies get copied.

## 5. Verify

1. **Read back with openpyxl** (`data_only=True` for cached values): sheet names and order (Changes last), the Changes rows and the Overview version box, key cells, counts, freeze panes, merged-range overlaps, and that no conditional format references another sheet.
2. **Regression:** after touching shared code, rebuild each workbook and compare every cell with its existing file (target 0 differences).
3. **Do not rely on LibreOffice.** Say plainly that bars, colours and dropdowns were not seen in Excel. The user's screenshots are the visual check: ask for one after a layout change and expect further rounds.
4. **Check the conditional-format XML:** open `xl/styles.xml` and `xl/worksheets/sheetN.xml` in the zip. A `<dxf>` with a fill and a border must not contain an empty side (`<left/>`); list the formula ranges and priorities (a lower number wins), and check the holiday and clash formats come before the bar formats.
5. **Check the schedule from the file:** read the plan back with openpyxl and test that no task holds an away day of its owner (the clash count is 0), that no owner has two overlapping tasks (same-day overlaps of hour-long tasks that follow each other, and parallel deployment steps on one day are by design), and that the end date and working days equal the Overview boxes.
6. **Compare a finished plan before and after a generator change:** build it into a scratch folder before the change and again after, and compare every part of the zip except `docProps/core.xml` (which holds a timestamp); the parts must be identical. Writing a header in a different order changes the merged-range order and fails this, so keep the old order for the old layout.
7. **Keep the check script and read columns by header name:** a small script that loads the plan, finds each column by its header (ID, Assigned To, Days, Start day, End day, Depends on), compares every resource's L, W and H with the leave source cell by cell, and counts clashes and overlaps. Re-run it after every change; the column letters move with the options, so letters in a check go stale.
8. **A change that shifts columns is a regression test:** rebuild the untouched plans and compare, and re-run the design scan with the timeline's first column found by header.

## 5a. Consistency scan

Run this on the saved file (openpyxl) before reporting a workbook done, and after any design change. A full scan found these; each is now a rule.

1. **One timeline everywhere:** the Holidays sheet uses the same Week, Weekday and Date rows (same fills, line colours, month on the first column of a month), the same Week boxes, day column width, default row height and zoom as the plan. Build both from one shared format factory (`make_tl`).
2. **One mark colour set:** H, L and W have the same soft fill and ink on the legend, strip, plan and Holidays sheet. No second copy of the hex values.
3. **Two cells never disagree on a shared edge:** where both neighbours set a colour, they set the same one. List disagreements by comparing each cell's right and bottom with the next cell's left and top, ignoring pairs where one side is empty. Fixed cases: the End date column carries the dark Week edge on its right (same as the first Week box's left); the first plan row has the header line colour on top (same as the Date row's bottom); the last name cell above the header band has the header line colour on its bottom; marks use the plain cell line on top and bottom (as the blank cells beside them) and white only between days.
4. **Input border is the plain cell line** in a daily entity (yellow fill and blue text mark the input), so no input edge differs from its neighbour.
5. **Spacer columns stay empty in every header row,** not filled in some rows and blank in the third.
6. **Outlines keep the week edge:** the clash outline uses the dark Week edge on a week's outer sides and the closing edge on the last row, like bars.
7. **Chips follow the table:** the Overview initials chip has the table's border, not a white one.
8. **Left as is:** a header cell's bottom (header line colour) against the first data row's top (cell line colour) in ordinary tables: a same-hue pair, treated as the table convention.

## 6. Working in a file the user edits

1. **The user's saved file wins.** Read it, update the generator to match, generate into `generated/` and compare (target 0 differences). Do not overwrite the user's file.
2. **A hand-edited working file is never regenerated.** Patch it in place, and keep a backup first. In-place edits with openpyxl drop formatting rules and cached values; for small changes patch the XML (sheet XML, shared strings, styles) instead, and say so.
3. **Excel re-saves cosmetic differences** (row heights, number-format escapes, the quotes round a sheet name in a formula such as `='Changes'!$B$6`). Compare values and formulas, not those.
4. **The user may edit the generated file, the shared copy or both,** and may have one open while you work. Before every rebuild: look for the Excel lock file (`~$name.xlsx`) next to each file, copy each file aside, compare it with the last build (every sheet, both ways, so an added or a cleared cell shows), take each edit into the generator, rebuild, and check the new build equals the user's file apart from the changes you added on purpose. Only then replace a file, and say where the backup is. Writing over a file the user has just saved loses their edits.
5. **A Changes row for an accepted edit:** an owner, oversight or allocation the user typed in the workbook is a change to the plan like any other: add the row (area, what, impact) when accepting it.

## 7. Reply

Lead with the file path and sheet list. List what changed, what is assumed and what was not checked. Flag open decisions as short numbered points.
