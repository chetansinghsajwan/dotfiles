# Excel Plan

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
2. **Rows above the header:** legend row, one availability row per person, the week date ranges, then the header with `Week N` merged over two columns.
3. **Outline:** phase rows at level 0, tasks at level 1, so the outline buttons collapse to phases.
4. **Type** is a dropdown (Epic, Feature, User Story, Task). **Estimate** reads the owner's hours per day from the Overview.
5. **Freeze panes** below the header and after Assigned To. Landscape, one page wide, zoom 120%, gridlines hidden.
6. **Holidays sheet:** a grid of person rows by working-day columns, mark dropdowns, a day count. Dates come from the start date on the Overview, never typed on the Holidays sheet.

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

## 4. Formulas

1. **Cached values:** write every formula with its computed value (`write_formula(..., value)`) so the file shows numbers in viewers that do not calculate.
2. **Inputs:** yellow fill, blue text, with data validation where there is a value set (On/Off, lists, numbers).
3. **Overview references are positional.** Never move Overview rows without updating the formulas and the row asserts in the builder; keep the first task row in one constant.
4. **Conditional formats must not refer to another sheet.** Excel flags the file as corrupt. Compute the value in a cell on the same sheet and point the format at that.
5. **Error markers:** suppress the green triangles with `ignore_errors` (formula_differs, formula_range, empty_cell_reference) over the used range.
6. **Merge format dicts** (`{**defaults, **overrides}`); passing a keyword twice raises `dict() got multiple values`.

## 5. Verify

1. **Read back with openpyxl** (`data_only=True` for cached values): sheet names and order (Changes last), the Changes rows and the Overview version box, key cells, counts, freeze panes, merged-range overlaps, and that no conditional format references another sheet.
2. **Regression:** after touching shared code, rebuild each workbook and compare every cell with its existing file (target 0 differences).
3. **Do not rely on LibreOffice.** Say plainly that bars, colours and dropdowns were not seen in Excel.

## 6. Working in a file the user edits

1. **The user's saved file wins.** Read it, update the generator to match, generate into `generated/` and compare (target 0 differences). Do not overwrite the user's file.
2. **A hand-edited working file is never regenerated.** Patch it in place, and keep a backup first. In-place edits with openpyxl drop formatting rules and cached values; for small changes patch the XML (sheet XML, shared strings, styles) instead, and say so.
3. **Excel re-saves cosmetic differences** (row heights, number-format escapes). Compare values and formulas, not those.

## 7. Reply

Lead with the file path and sheet list. List what changed, what is assumed and what was not checked. Flag open decisions as short numbered points.
