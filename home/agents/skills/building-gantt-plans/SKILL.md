---
name: building-gantt-plans
description: Builds and reviews project plan Gantt charts as a formula-driven Excel workbook and as an HTML page. Use when creating, changing, checking or restyling a plan with phases, tasks, owners, working-day scheduling, leave and availability, or when turning a plan into an Excel or HTML view. A team leave tracker without a plan belongs to the building-leave-trackers skill.
---

# Building Gantt Plans

One schedule model, rendered as an Excel workbook or an HTML page. The model decides what the chart means, and the format files decide how it looks and how it is built.

## Reading the bundled files

- Read `references/schedule-model.md` first for any task. It holds the shared model: phases, tasks, working-day chain, bars, owners, availability and Overview inputs.
- To build or change the workbook, read `references/excel.md`: sheets, columns, formulas with cached values, conditional formats, building and verifying with xlsxwriter and openpyxl, and how to work in a file the user edits.
- To build or change the HTML plan, read `references/html.md`: data flow, logic, layout, behaviour, design and how to verify it.
- To build the HTML plan, copy `assets/plan_view_template.html`, `scripts/make_html.py` and `scripts/plan_export.py` into one folder next to the workbook generator. Run `make_html.py PLAN.json` in that folder to embed the JSON in the template, and call `plan_export.write_json` from the generator to write the JSON.
- To choose or change colours, read `references/theme.md`.
- To name a part of the workbook, read `references/parts.md`. It names every part (Legend, Availability strip, Timeline header, Week box, Holiday column, Bars and so on).

## Plan rules

1. Build both views from the generator's constants. The HTML plan shows the same phases, tasks, dates and availability as the workbook, recomputes the schedule with the same rules, and must match it.
2. Derive dates from durations and one start date, so that changing an input moves the chart.
3. Show inputs in yellow with blue text. Make everything else a formula or fixed text.
4. Mark every guessed or copied duration as an assumption, on the sheet and in the reply.
5. Put auto-generated files in a `generated/` subfolder, not beside the user's files. Create a deliverable elsewhere only when asked.
6. State in the reply which files were not opened in Excel or a browser.
7. Extend a plan generator the project already holds instead of writing a second one. Add per-entity options that leave every other plan unchanged (`references/excel.md`).
8. Use the part names from `references/parts.md` in replies, the decision log and the code.
9. Show palette options as a rendered preview, never as hex codes (`references/theme.md`).
10. Expect layout changes in rounds: the user checks the sheet in Excel and sends a screenshot, and edges, lines and colours get refined. Write each rule into this skill when it is settled.
11. Keep column A as padding on every sheet. Add a new column after A and shift everything to its right. Build formulas from column variables, never letters.
12. Find columns by header name in checks, because the column letters move with the entity's options (`references/excel.md` section 5).
13. Give a conditional-format border all four sides, because a side left out clears the cell's own border (`references/excel.md` section 4 item 7).
14. Build a template for the team from the generator as the latest plan with the entity's content removed, never as a hand-edited copy of a finished plan (`references/excel.md` section 2a item 15).
