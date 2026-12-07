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

## Quick rules

1. **Same data, two views:** both are built from the generator's constants. The HTML plan shows the same phases, tasks, dates and availability, recomputes the schedule with the same rules, and must match the workbook.
2. **Formula driven:** dates come from durations and one start date. Change an input and the chart moves.
3. **Inputs are yellow with blue text.** Everything else is a formula or fixed text.
4. **Never leave an unconfirmed number unmarked:** a guessed or copied duration is an assumption, on the sheet and in the reply.
5. **Auto-generated files go in a `generated/` subfolder**, not beside the user's files. Create a deliverable elsewhere only when asked.
6. **Say what was not checked:** files were not opened in Excel or a browser unless they were.
7. **Reference implementation:** a project may already hold a plan generator. Prefer extending it over writing a second one.
