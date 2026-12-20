# Parts and Names

One name for each part of the workbook, so a change request can point at it ("the Week box edge", "the Holiday column") and the generator, the skill and the replies use the same words. A name means one thing only. Use these names in replies, in the decision log and in generator comments and function names.

## 1. Plan sheet, top to bottom

1. **Title:** the sheet title in the first row.
2. **Legend:** the three swatches (H, L, W) with their labels, beside the Title.
3. **Availability strip:** the rows below the Legend, one per person. A **Mark** is one cell of it: H, L or W on a soft fill.
4. **Timeline header:** three rows above the plan, top to bottom:
   - **Week row:** `Week N`, relative to the plan, from 1, centred across the week.
   - **Weekday row:** Mon to Fri in three letters.
   - **Date row:** the day of the month, with the month on the first column of each month.
5. **Column labels:** the labels of the table columns, in the same row as the Date row.
6. **Table columns:** left of the timeline, after the **Padding column** (column A, always empty): **ID column** (1, 1.6, 1.6.1), Task column (Phase / Task), Owner column (Assigned To), **Oversight column** and **Watch and learn column** (inputs: the person who oversees a task and the person who watches it to learn), **Estimate column** (Estimate (h), before Days), Days, Start day, End day, Start date, End date; then the **Detail columns** after the timeline: Type, Activity, **Risk columns** (Risk %, Risk comment), Description, Assumptions / Comments. The **Depends on column** (the predecessor's ID, an input) and the **Depends on task column** (its name, a formula) sit in the Detail columns, after Activity, unless the entity sets `deps_left`: then they sit in the left block after the Watch and learn column.
7. **Plan rows:** **Phase row** (the phase name, its days and bar), **Task row** (one task), **Detail row** (a line under a task with no time of its own; also called a **Checklist row** when it lists the parts of a task, such as the five Power BI tools) and the **Closing row** (the empty row under the last plan row that draws the bottom of the Week boxes).
8. **Timeline:** the grid right of the Date columns. A **Day column** is one working day. A **Week box** is five Day columns inside a box. A **Week edge** is the dark line on the outer side of a week's first and last day, above the first Availability row and under the last Plan row (the top of the Closing row); no Mark, bar or highlight may hide it. A **Day line** is the light line between days: on the Weekday and Date rows, and in white between the days of a bar and between neighbouring Marks.
9. **Holiday column:** the plan rows of a Day column that is a public holiday, filled in the holiday colour, with the same Day lines and row lines as the other cells. It starts at the first Plan row; the Timeline header is not highlighted. The Availability strip shows the holiday as an H Mark.
10. **Bars:** a **Phase bar** (solid tint on a Phase row), a **Task bar** (lighter tint on a Task row), a **Bar cell** (one Day column of a bar) and the **Initials cell** (the first Bar cell of a task bar, the only one with the member's initials). A **Clash outline** is the red outline on a Bar cell where the owner is on holiday or leave.

## 2. Overview sheet

1. **Key boxes:** CRM box, HRM box, Start box, End box, Working days box, Weeks box, Version box, Updated box.
2. **Pre-start note:** the set-up before the Start date.
3. **Resources table:** one row per person (Name, Role, Reliance, Allocation, Hours per day, Planned days, Planned hours, Notes, Gantt initials, Joins, Leaves, Window check).
4. **Optional phases table:** the On/Off switch and days of each optional phase.
5. **Global assumptions:** the list of plan-wide assumptions.
6. **Style legend:** the block under the Global assumptions that shows each style used in the plan (not the Legend of the three Marks on the Plan sheet).

## 3. Other sheets

1. **Scoping Overview:** PMS box, HRM box, Status count and Notes.
2. **Scoping Questions:** the **Question table** with **Section bands** and the **Status column**.
3. **Holidays & WFH:** the **Leave grid** (a row per person, a Day cell per working day, each holding H, L, W or blank) and the **Days off column**; its Week, Weekday and Date rows (the same Timeline header as the plan) sit above the grid, inside the same **Week boxes**.
4. **Changes:** the **Change table** (newest first) and the **Newest-row check**.

## 4. Naming rules

1. **Reuse, do not invent:** pick a name from this file; add a new one here, with one line saying what it is, before using it.
2. **Same word everywhere:** a Mark is never "badge" or "tag"; a Bar cell is never "slot". Old "slot" wording applies only to the weekly layout.
3. **Column A is the Padding column** on every sheet: nothing is written in it and no new column goes there.
4. **Colour names follow the part:** "Holiday colour" is the one colour of the holiday in the Legend, the Marks and the Holiday column.
