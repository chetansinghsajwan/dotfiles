---
name: building-leave-trackers
description: Builds and updates a team leave tracker Excel workbook with names down the side, working days across, and L (leave), W (work from home) and H (public holiday) codes, in the layout of a plan workbook's Holidays and WFH sheet. Use when asked to create, extend, re-date or add leave, WFH or holidays to a team leave tracker. Gantt plans are built by the building-gantt-plans skill.
---

# Building Leave Trackers

A script builds the workbook from a JSON config, so a change to the team, the window, the holidays or the leave is a config edit and a rebuild. Never edit the workbook by hand.

## Bundled files

- Run `scripts/build.py` as `uv run scripts/build.py CONFIG.json OUT.xlsx`. It needs `uv`, which brings `openpyxl` and `beartype`.
- To change how the config is read and checked, read `scripts/config.py`.
- To change the Leave Tracker sheet, read `scripts/tracker_sheet.py`.
- To change the Holidays sheet, read `scripts/holidays_sheet.py`.
- To change the palette, fonts or fills, read `scripts/style.py`.
- To start a new config, copy `assets/config.example.json`: a small example team, a 2026 window, four example holidays and no leave.

## Building the tracker

1. Start from the planner's local config in `.agents-local/leave-tracker/config.json` (git-ignored, holds the real leave), or copy `assets/config.example.json`. The keys are `title`, `names` (plain names, or objects with `name`, `business`, `role`), `team_business`, `business_colors`, `start`, `end`, `holidays` (`date`, `name`, `type`, `source`), `entries` (`name`, `code` L or W, `from`, `to`) and `notes`.
2. Run `build.py` with the config and an output path. It prints every entry day that fell outside the window. Tell the user about those days, and never drop them silently.
3. Name the file `YYMMDD <Team> - Leave tracker vN.xlsx` (or by the user's naming rule) in `.agents-local/leave-tracker/`. Write a new version as a new file and move the older ones to `00. Archive/`.
4. Ask the user to open the file in Excel and look, because the script cannot recalculate or render here. Formulas, rotated holiday names and conditional formatting stay unchecked until someone opens the file.

## Laying out the tracker

- Put the Name, Business and Role columns first. Show a business listed in `business_colors` in its colour on the name and business, so guests such as a client's contacts stand out. With `team_business` set, the Team on leave and Team WFH rows count only that business.
- Follow the layout of a plan workbook's Holidays and WFH sheet (the `building-gantt-plans` skill): Name, Business, Role and Leave on the left, weeks of working days across, one row per person. Never turn it into a list or a log.
- Use the tracker's own palette and Segoe UI. Never apply an organisation's Office template or brand colours unless asked.
- Use these codes: `L` personal leave (red), `W` work from home (blue), `H` public holiday (amber). People type L or W, and a drop-down allows only those two.
- Show no weekends. Make every date a formula off the start-date cell (`WORKDAY`), so the start date is an input.
- Show each holiday's name in the Holiday row, rotated 90 degrees and looked up from the Holidays sheet by date, with the column shaded. Let the row scroll with the names while the title and date header stay frozen.
- Count per person Leave (L) and WFH (W). Put two rows under the names that count the team on leave and WFH each day. Highlight today's column and put a divider on each Monday.
- Give the Holidays sheet fixed rows 6 to 80 with a date, name, type, weekday and source. New holidays go in the spare rows and appear on the tracker.

## Handling tracker data

- Entries sit in fixed columns. Changing the start date shifts the dates but not the typed L and W, so re-date by editing the config and rebuilding.
- Never mark L on a public holiday. The day is already H, so leave it as H and say so.
- List weekend holidays on the Holidays sheet, with no column for them.
- Never guess data. Take holidays from the holiday list the user names for each year, and leave and WFH from the user or from a plan's Holidays and WFH sheet. If people work in different locations, they need their own holiday lists: ask.
- Never lose an entry. If the window moves, report the days that no longer fit.
- Keep personal data local. Real leave lives in `.agents-local/`, not in a repo, and only the example config is committed.

## Changing the generator

Keep one module per concern and follow the `writing-python` skill's rules (keyword arguments, annotations with beartype, Google docstrings with examples). Check with `pytest --doctest-modules` from `scripts/` and `ruff`.
