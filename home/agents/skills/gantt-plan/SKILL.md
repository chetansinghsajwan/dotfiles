---
name: gantt-plan
description: Build and review project plan Gantt charts, in Excel (formula-driven workbook) and HTML. Use when creating, changing, checking or restyling a plan with phases, tasks, owners, working-day scheduling, leave and availability, or when turning a plan into an Excel or HTML view. Holds the schedule model shared by both formats and the rules for each.
---

# Gantt Plan

One schedule model, rendered as an Excel workbook or an HTML page. The model decides what the chart means; the format files decide how it looks and how it is built.

Files:

- `schedule-model.md`: the shared model: phases, tasks, working-day chain, bars, owners, availability, Overview inputs. Read first.
- `excel.md`: the workbook: sheets, columns, formulas with cached values, conditional formats, building and verifying with xlsxwriter and openpyxl, and how to work in a file the user edits.
- `html.md`: the HTML plan: data flow, logic, layout, behaviour, design and how to verify it. `reference/` holds the template, the builder and the JSON exporter.
- `theme.md`: colours and tokens for the plan.
- `parts.md`: the name of every part of the workbook (Legend, Availability strip, Timeline header, Week box, Holiday column, Bars and so on). Use these names when talking about the sheet.

## Quick rules

1. **Same data, two views:** both are built from the generator's constants. The HTML plan shows the same phases, tasks, dates and availability, recomputes the schedule with the same rules, and must match the workbook.
2. **Formula driven:** dates come from durations and one start date. Change an input and the chart moves.
3. **Inputs are yellow with blue text.** Everything else is a formula or fixed text.
4. **Never leave an unconfirmed number unmarked:** a guessed or copied duration is an assumption, on the sheet and in the reply.
5. **Auto-generated files go in a `generated/` subfolder**, not beside the user's files. Create a deliverable elsewhere only when asked.
6. **Say what was not checked:** files were not opened in Excel or a browser unless they were.
7. **Reference implementation:** a project may already hold a plan generator. Prefer extending it over writing a second one, with per-entity options that leave every other plan unchanged (`excel.md`).
8. **Names:** use the part names in `parts.md` in replies, the decision log and the code.
9. **Colours are shown, not listed:** offer palette options as a rendered preview, never as hex codes (`theme.md`).
10. **Layout changes go in rounds:** the user checks the sheet in Excel and sends a screenshot; expect to refine edges, lines and colours, and write each rule into the skill as it is settled.
11. **Column A stays padding** on every sheet. A new column goes after A, and everything to its right shifts; build formulas from column variables, never letters.
12. **Checks find columns by header name,** because the column letters move with the entity's options (`excel.md` section 5).
13. **A conditional-format border needs all four sides:** a side left out clears the cell's own border (`excel.md` section 4 item 7).
14. **A template for the team** is the latest plan with the entity's content removed, built from the generator (`excel.md` section 2a item 15), never a hand-edited copy of a finished plan.
