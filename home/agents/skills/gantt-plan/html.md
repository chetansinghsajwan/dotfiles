# HTML Plan

A single local HTML file that shows the same plan as the Excel workbook, with a few controls. The reference files are in `reference/`: `plan_view_template.html` (the page, with a `/*DATA*/null` placeholder), `make_html.py` (embeds the JSON) and `plan_export.py` (writes the JSON from a generator's constants). A project copies them next to its workbook generator and calls `plan_export.write_json` from it.

## 1. Data flow

1. **Generator to JSON:** the workbook generator writes `<name>-plan.json` at the same time as the xlsx, from the same constants, so the two cannot drift.
2. **JSON to page:** `make_html.py` replaces the placeholder in the template with the JSON and writes `<name>-plan.html`. The page makes no requests except the Poppins font.
3. **JSON shape:** `name`, an optional `subtitle`, `start` (ISO date), `preSetup`, `assumptions`, `colors` (Discovery, Build, Test, Release, Buffer), `resources` (name, role, reliance, hours, initial), `optional` (days, min, why per optional phase), `phases` (label, type, kind, days, optional, tasks with title, who, days, phaseDay, activity, desc, assume, an optional day rule and an optional `overrunOk` that exempts the task from the overrun check) and `marks` (per person, ISO date to H, L or W) and `changes` (version, date, by, area, change, reason, impact).

## 2. Logic

1. **Same rules as the workbook:** the page recomputes the schedule in JavaScript from `schedule-model.md`: chain phases, parallel phases (`with_first` starts with the first chain phase, `with_next` starts with the next one; `chain` is the default), task start and end, optional-phase day rules, day columns (Monday to Friday), availability (holiday over leave over WFH in a day), clash, and the red days cell when a task runs past its phase.
2. **Working days to dates:** a working day maps to a date from the start date, skipping weekends. Weeks are `ceil(longest end / 5)`.
3. **The page must match the workbook:** the default schedule equals the workbook's Start day and End day for every row, and the totals match, also with an optional phase switched on.

## 3. Layout

1. **Header:** title and one line of context; a card with five stats (Start as an input, End, Working days, Weeks, Planned hours); the controls; the pre-start note; the legend.
2. **Controls:** optional-phase switches with a days input each, person chips (All and each person), Expand all and Collapse all.
3. **Gantt:** one scroll area with sticky header rows and a sticky first column. Columns: Phase / Task, Assigned, Days, Start, End, then one column per working day (Monday to Friday) with a box around every week; the member's initials appear only in the first cell of a bar. Rows: one availability row per person, then the three header rows (week number relative to the plan from 1, weekday in three letters, date), then phases with their tasks. The template in `reference/` still has the half-week slots and the older header; change it to this layout when an HTML plan is built.
4. **Below the chart:** assumptions list and the team table with the initials key.
5. **Changes tab:** a second tab beside the chart with the version history from the JSON `changes` list, newest first, same content as the workbook sheet. Not built yet: the exporter writes `changes` and `windows` when the plan sets them, but the template does not show them.

## 4. Behaviour

1. **Collapse:** clicking a phase row collapses or expands its tasks.
2. **Optional phases:** switching an optional phase On adds the phase and recomputes every date and the totals; the days input changes its length (not below the minimum).
3. **Person filter:** shows only that person's tasks (phases without any are hidden) and only their availability row.
4. **Start date:** changing it moves every date; leave and WFH marks stay on their calendar dates.
5. **Details:** hovering a task label shows its description, assumptions, activity and hours.

## 5. Design

1. **Style:** shadcn-like: soft grey page, white cards with a 1px border, 10px radius, a light shadow, pill chips, Poppins (system fallback).
2. **Colours:** the workbook's phase colours. Phase name cells use the colour faded 65% toward white; phase bars are the solid colour; task bars are faded 60% with the owner's initials in the colour darkened 50%. Availability uses solid fills (HOL #b26a00, LEAVE #c0392b, WFH #2f6db5) with white bold italic text. A clash is a 1.5px red outline on the task cell.
3. **Inputs:** yellow fill with blue text, as in the workbook.
4. **Print:** controls hidden and the scroll area unlimited.

## 6. Verify

1. **Headless DOM test (jsdom via npm):** load the HTML, compare the schedule with the workbook's cached Start day and End day for every row (0 differences), then drive the real controls: an optional-phase switch, the person filter, collapse and expand, the HOL marks and clash outlines, and the start date.
2. **Say that it was not seen in a real browser** unless it was.
