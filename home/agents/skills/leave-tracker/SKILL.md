---
name: leave-tracker
description: Build or update a team leave tracker Excel: names down the side, working days across, L (leave), W (work from home) and H (public holiday) codes, in the layout of a plan workbook's Holidays & WFH sheet. Use when asked to create, extend, re-date or add leave, WFH or holidays to a team leave tracker.
---

# Leave Tracker

A generated workbook, not a hand-edited one: a script builds it from a JSON config, so a change
to the team, the window, the holidays or the leave is a config edit and a rebuild.

Files:

- `scripts/build.py`: entry point. `uv run build.py CONFIG.json OUT.xlsx` (needs `uv`, which brings
  `openpyxl` and `beartype`).
- `scripts/config.py`: reads and checks the config.
- `scripts/tracker_sheet.py`: the Leave Tracker sheet.
- `scripts/holidays_sheet.py`: the Holidays sheet.
- `scripts/style.py`: palette, fonts, fills.
- `config.example.json`: a small example team, a 2026 window, four example holidays and no leave.

## Process

1. **Config:** start from the planner's local config in `.agents-local/leave-tracker/config.json`
   (git-ignored, holds the real leave), or copy `config.example.json`. Keys: `title`, `names` (plain names, or objects with `name`, `business`, `role`),
   `team_business`, `business_colors`, `start`, `end`, `holidays` (`date`, `name`, `type`, `source`), `entries` (`name`, `code` L or W,
   `from`, `to`), `notes`.
2. **Build:** run `build.py` with the config and an output path. It prints every entry day that
   fell outside the window; tell the user about those, never drop them silently.
3. **Name and keep:** `YYMMDD <Team> - Leave tracker vN.xlsx` (or the user's naming rule) in
   `.agents-local/leave-tracker/`. A new version is a new file; move the older ones to `00. Archive/`.
4. **Open it in Excel and look:** the script cannot recalculate or render here. Formulas,
   rotated holiday names and conditional formatting are unchecked until someone opens the file.

## Layout

- **People:** Name, Business and Role columns come first. A business listed in `business_colors`
  shows its colour on the name and business, so guests such as a client's contacts stand out.
  With `team_business` set, the Team on leave and Team WFH rows count only that business.
- **Follows a plan workbook's Holidays & WFH sheet** (the `gantt-plan` skill): Name, Business, Role and
  Leave on the left, weeks of working days across, one row per person. Do not turn it into a list or a
  log.
- **Design:** modern, with its own palette and Segoe UI. Do not apply an organisation's Office
  template or brand colours to it unless asked.
- **Codes:** `L` personal leave (red), `W` work from home (blue), `H` public holiday (amber).
  People type L or W; a drop-down allows only those two.
- **Dates:** weekends are not shown. Every date is a formula off the start-date cell
  (`WORKDAY`), so the start date is an input.
- **Holiday row:** shows each holiday's name, rotated 90 degrees, looked up from the Holidays
  sheet by date; the column is shaded. It scrolls with the names, while the title and date header
  stay frozen.
- **Counts:** per person Leave (L) and WFH (W). Two rows under the names count the team on leave and WFH each day. Today's
  column is highlighted and each Monday has a divider.
- **Holidays sheet:** fixed rows 6 to 80, a date, name, type, weekday and source. New holidays go
  in the spare rows and appear on the tracker.

## Rules

- **Entries sit in fixed columns.** Changing the start date shifts the dates but not the typed
  L and W, so re-date by editing the config and rebuilding.
- **Do not mark L on a public holiday.** The day is already H, so leave it as H and say so.
- **Weekend holidays** are listed on the Holidays sheet but have no column.
- **Do not guess data.** Holidays come from the holiday list the user names for each year;
  leave and WFH from the user or from a plan's Holidays & WFH sheet. If people work in different
  locations they need their own holiday lists: ask.
- **Never lose an entry:** if the window moves, report the days that no longer fit.
- **Personal data stays local:** real leave lives in `.agents-local/`, not in a repo; only the
  example config is committed.

## Changing the generator

Keep one module per concern and the `python` skill's rules (keyword arguments, annotations with
beartype, Google docstrings with examples). Check with `pytest --doctest-modules` from
`scripts/` and `ruff`.
