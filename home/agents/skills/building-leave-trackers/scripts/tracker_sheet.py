"""The Leave Tracker sheet: names down the side, working days across, L/W codes in the cells.

The layout follows the "Holidays & WFH" sheet of a plan workbook: a Leave and WFH count per
person, a header block of month, weekday and date, and a holiday row.

Example:
    >>> TrackerRows.FIRST_NAME
    9
"""

from datetime import date

from beartype import beartype
from holidays_sheet import DATE_RANGE, NAME_RANGE
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.worksheet import Worksheet
from style import CENTER, CODE_COLORS, LEFT, Palette, make_font, solid_fill, thin_side

from config import Config, working_days

SHEET_NAME = "Leave Tracker"
NAME_COLUMN = 2
BUSINESS_COLUMN = 3
ROLE_COLUMN = 4
LEAVE_COLUMN = 5
WFH_COLUMN = 6
FIRST_DAY_COLUMN = 7
DAY_COLUMN_WIDTH = 5
HOLIDAY_ROW_HEIGHT = 112
NAME_ROW_HEIGHT = 24

WIDTHS_BEFORE_DAYS = {
    1: 2,
    NAME_COLUMN: 18,
    BUSINESS_COLUMN: 15,
    ROLE_COLUMN: 10,
    LEAVE_COLUMN: 7,
    WFH_COLUMN: 7,
}

DEFAULT_NOTES = (
    "Entries sit in fixed columns: change the start date only on a blank tracker, or the entries will land on other dates.",
)


class TrackerRows:
    """Row numbers of the tracker, top to bottom."""

    TITLE = 1
    HELP = 2
    CONTROLS = 3
    GAP = 4
    MONTH = 5
    WEEKDAY = 6
    DATE = 7
    HOLIDAY = 8
    FIRST_NAME = 9


@beartype
def build_tracker_sheet(*, wb: Workbook, config: Config) -> list[tuple[str, date]]:
    """Fill the Leave Tracker sheet and return the entry days it could not place.

    Args:
        wb: Workbook whose active sheet becomes the tracker.
        config: Tracker config: team, window, entries and notes.

    Returns:
        The (name, day) pairs of entries that fall outside the window or on a weekend,
        so the caller can tell the user they are not on the grid.

    Example:
        >>> from config import parse_config
        >>> config = parse_config(raw={"names": ["A"], "start": "2026-12-01", "end": "2026-12-31"})
        >>> build_tracker_sheet(wb=Workbook(), config=config)
        []
    """
    days = working_days(start=config.start, end=config.end)
    last_column = FIRST_DAY_COLUMN + len(days) - 1
    last_name_row = TrackerRows.FIRST_NAME + len(config.names) - 1

    ws = wb.active
    ws.title = SHEET_NAME
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = Palette.ACCENT

    _set_sizes(ws=ws, last_column=last_column, last_name_row=last_name_row)
    _write_title(ws=ws, title=config.title)
    _write_controls(ws=ws, start=config.start)
    _write_headers(ws=ws, days=days, last_column=last_column)
    _write_names(
        ws=ws, config=config, last_column=last_column, last_name_row=last_name_row
    )
    _write_team_counts(
        ws=ws,
        team_business=config.team_business,
        last_column=last_column,
        last_name_row=last_name_row,
    )

    skipped = _place_entries(ws=ws, config=config, days=days)

    _add_conditional_formats(
        ws=ws, last_column=last_column, last_name_row=last_name_row
    )
    _add_validation(ws=ws, last_column=last_column, last_name_row=last_name_row)
    _write_notes(ws=ws, config=config, row=last_name_row + 4)

    ws.freeze_panes = ws.cell(row=TrackerRows.HOLIDAY, column=FIRST_DAY_COLUMN)
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return skipped


@beartype
def _set_sizes(*, ws: Worksheet, last_column: int, last_name_row: int) -> None:
    """Set column widths and row heights."""
    for column, width in WIDTHS_BEFORE_DAYS.items():
        ws.column_dimensions[get_column_letter(column)].width = width
    for column in range(FIRST_DAY_COLUMN, last_column + 1):
        ws.column_dimensions[get_column_letter(column)].width = DAY_COLUMN_WIDTH

    heights = {
        TrackerRows.TITLE: 32,
        TrackerRows.HELP: 18,
        TrackerRows.CONTROLS: 26,
        TrackerRows.GAP: 8,
        TrackerRows.MONTH: 15,
        TrackerRows.WEEKDAY: 15,
        TrackerRows.DATE: 20,
        TrackerRows.HOLIDAY: HOLIDAY_ROW_HEIGHT,
        last_name_row + 1: 18,
        last_name_row + 2: 18,
    }
    for row, height in heights.items():
        ws.row_dimensions[row].height = height
    for row in range(TrackerRows.FIRST_NAME, last_name_row + 1):
        ws.row_dimensions[row].height = NAME_ROW_HEIGHT


@beartype
def _write_title(*, ws: Worksheet, title: str) -> None:
    """Write the title and the one-line help text."""
    cell = ws.cell(row=TrackerRows.TITLE, column=2, value=title)
    cell.font = make_font(size=18, bold=True)
    cell.alignment = Alignment(vertical="center")

    help_text = (
        "Type L for personal leave or W for work from home in a day's cell. Public holidays "
        "(shown by name) fill in from the Holidays sheet. Weekends are not shown."
    )
    ws.cell(row=TrackerRows.HELP, column=2, value=help_text).font = make_font(
        size=9, color=Palette.MUTED
    )


@beartype
def _write_controls(*, ws: Worksheet, start: date) -> None:
    """Write the start-date input and the H/L/W legend."""
    row = TrackerRows.CONTROLS
    label = ws.cell(row=row, column=2, value="Start date")
    label.font = make_font(size=9, bold=True, color=Palette.MUTED)
    label.alignment = Alignment(horizontal="right", vertical="center")

    ws.merge_cells(range_string=f"C{row}:E{row}")
    start_cell = ws.cell(row=row, column=3, value=start)
    start_cell.number_format = "dd mmm yyyy"
    start_cell.font = make_font(bold=True, color=Palette.ACCENT)
    start_cell.alignment = CENTER
    for column in (3, 4, 5):
        cell = ws.cell(row=row, column=column)
        cell.fill = solid_fill(color=Palette.ACCENT_SOFT)
        cell.border = Border(
            top=thin_side(color=Palette.ACCENT),
            bottom=thin_side(color=Palette.ACCENT),
            left=thin_side(color=Palette.ACCENT) if column == 3 else None,
            right=thin_side(color=Palette.ACCENT) if column == 5 else None,
        )

    legend = (
        ("H", "Public holiday", FIRST_DAY_COLUMN),
        ("L", "Personal leave", FIRST_DAY_COLUMN + 7),
        ("W", "Work from home", FIRST_DAY_COLUMN + 14),
    )
    for code, text, first_column in legend:
        background, foreground = CODE_COLORS[code]
        chip = ws.cell(row=row, column=first_column, value=code)
        chip.fill = solid_fill(color=background)
        chip.font = make_font(bold=True, color=foreground)
        chip.alignment = CENTER

        ws.merge_cells(
            start_row=row,
            start_column=first_column + 1,
            end_row=row,
            end_column=first_column + 5,
        )
        label_cell = ws.cell(row=row, column=first_column + 1, value=text)
        label_cell.font = make_font(size=9, color=Palette.MUTED)
        label_cell.alignment = LEFT


@beartype
def _write_headers(*, ws: Worksheet, days: list[date], last_column: int) -> None:
    """Write the month, weekday, date and holiday rows; every date is a formula off the start cell."""
    for row in (TrackerRows.MONTH, TrackerRows.WEEKDAY, TrackerRows.DATE):
        for column in range(2, last_column + 1):
            ws.cell(row=row, column=column).fill = solid_fill(color=Palette.BAND)

    labels = (
        (NAME_COLUMN, "Name"),
        (BUSINESS_COLUMN, "Business"),
        (ROLE_COLUMN, "Role"),
        (LEAVE_COLUMN, "Leave"),
        (WFH_COLUMN, "WFH"),
    )
    for column, text in labels:
        cell = ws.cell(row=TrackerRows.DATE, column=column, value=text)
        cell.font = make_font(size=9, bold=True, color=Palette.MUTED)
        cell.alignment = (
            LEFT if column in (NAME_COLUMN, BUSINESS_COLUMN, ROLE_COLUMN) else CENTER
        )

    holiday_color = CODE_COLORS["H"][1]
    for index in range(len(days)):
        column = FIRST_DAY_COLUMN + index
        letter = get_column_letter(column)
        date_ref = f"{letter}{TrackerRows.DATE}"

        formula = (
            "=WORKDAY($C$3-1,1)"
            if index == 0
            else f"=WORKDAY({get_column_letter(column - 1)}{TrackerRows.DATE},1)"
        )
        date_cell = ws.cell(row=TrackerRows.DATE, column=column, value=formula)
        date_cell.number_format = "d"
        date_cell.font = make_font(bold=True)
        date_cell.alignment = CENTER

        weekday_cell = ws.cell(
            row=TrackerRows.WEEKDAY,
            column=column,
            value=f'=LEFT(TEXT({date_ref},"ddd"),1)',
        )
        weekday_cell.font = make_font(size=8, color=Palette.MUTED)
        weekday_cell.alignment = CENTER

        month_text = f'TEXT({date_ref},"mmm")&"\'"&TEXT({date_ref},"yy")'
        if index == 0:
            month_formula = f"={month_text}"
        else:
            previous_ref = f"{get_column_letter(column - 1)}{TrackerRows.DATE}"
            month_formula = (
                f'=IF(MONTH({date_ref})<>MONTH({previous_ref}),{month_text},"")'
            )
        month_cell = ws.cell(row=TrackerRows.MONTH, column=column, value=month_formula)
        month_cell.font = make_font(size=8, bold=True, color=Palette.ACCENT)
        month_cell.alignment = Alignment(horizontal="left", vertical="center")

        holiday_formula = (
            f'=IFERROR(INDEX({NAME_RANGE},MATCH({date_ref},{DATE_RANGE},0)),"")'
        )
        holiday_cell = ws.cell(
            row=TrackerRows.HOLIDAY, column=column, value=holiday_formula
        )
        holiday_cell.font = make_font(size=8, bold=True, color=holiday_color)
        holiday_cell.alignment = Alignment(
            textRotation=90, horizontal="center", vertical="center"
        )

    label = ws.cell(row=TrackerRows.HOLIDAY, column=2, value="Public holiday")
    label.font = make_font(size=9, bold=True, color=holiday_color)
    label.alignment = LEFT

    for column in range(2, last_column + 1):
        ws.cell(row=TrackerRows.HOLIDAY, column=column).border = Border(
            bottom=thin_side(color=Palette.DIVIDER)
        )


@beartype
def _write_names(
    *, ws: Worksheet, config: Config, last_column: int, last_name_row: int
) -> None:
    """Write one row per team member with their counts; the day cells stay empty for typing."""
    first_letter, last_letter = (
        get_column_letter(FIRST_DAY_COLUMN),
        get_column_letter(last_column),
    )
    for offset, person in enumerate(config.people):
        row = TrackerRows.FIRST_NAME + offset
        day_range = f"{first_letter}{row}:{last_letter}{row}"

        # A business with its own colour shows it on the name and the business, so a guest team stands out.
        name_cell = ws.cell(row=row, column=NAME_COLUMN, value=person.name)
        name_cell.font = make_font(bold=True, color=person.color or Palette.INK)
        name_cell.alignment = LEFT

        business_cell = ws.cell(
            row=row, column=BUSINESS_COLUMN, value=person.business or None
        )
        business_cell.font = make_font(size=9, color=person.color or Palette.MUTED)
        business_cell.alignment = LEFT

        role_cell = ws.cell(row=row, column=ROLE_COLUMN, value=person.role or None)
        role_cell.font = make_font(size=9, color=Palette.MUTED)
        role_cell.alignment = LEFT

        ws.cell(row=row, column=LEAVE_COLUMN, value=f'=COUNTIF({day_range},"L")')
        ws.cell(row=row, column=WFH_COLUMN, value=f'=COUNTIF({day_range},"W")')
        for column in (LEAVE_COLUMN, WFH_COLUMN):
            cell = ws.cell(row=row, column=column)
            cell.font = make_font(color=Palette.MUTED)
            cell.alignment = CENTER

        for column in range(2, last_column + 1):
            cell = ws.cell(row=row, column=column)
            cell.border = Border(bottom=thin_side())
            if column >= FIRST_DAY_COLUMN:
                cell.font = make_font(bold=True)
                cell.alignment = CENTER


@beartype
def _write_team_counts(
    *, ws: Worksheet, team_business: str, last_column: int, last_name_row: int
) -> None:
    """Write the two rows under the names that count who is on leave and who is WFH each day.

    With a `team_business`, only people of that business are counted, so guests such as a
    client's contacts show in the grid but not in the team's numbers.
    """
    business_letter = get_column_letter(BUSINESS_COLUMN)
    business_range = f"${business_letter}${TrackerRows.FIRST_NAME}:${business_letter}${last_name_row}"
    rows = (
        (last_name_row + 1, "L", "Team on leave"),
        (last_name_row + 2, "W", "Team WFH"),
    )
    for row, code, label in rows:
        label_cell = ws.cell(row=row, column=2, value=label)
        label_cell.font = make_font(size=9, bold=True, color=Palette.MUTED)
        label_cell.alignment = LEFT

        for column in range(FIRST_DAY_COLUMN, last_column + 1):
            letter = get_column_letter(column)
            day_range = f"{letter}{TrackerRows.FIRST_NAME}:{letter}{last_name_row}"
            formula = (
                f'=COUNTIFS({day_range},"{code}",{business_range},"{team_business}")'
                if team_business
                else f'=COUNTIF({day_range},"{code}")'
            )
            cell = ws.cell(row=row, column=column, value=formula)
            cell.number_format = "0;;;"
            cell.font = make_font(size=9, bold=True, color=CODE_COLORS[code][1])
            cell.alignment = CENTER


@beartype
def _place_entries(
    *, ws: Worksheet, config: Config, days: list[date]
) -> list[tuple[str, date]]:
    """Type each entry's code into its day cells; return the days that are not on the grid."""
    column_of_day = {day: FIRST_DAY_COLUMN + index for index, day in enumerate(days)}
    row_of_name = {
        name: TrackerRows.FIRST_NAME + index for index, name in enumerate(config.names)
    }

    skipped: list[tuple[str, date]] = []
    for entry in config.entries:
        day = entry.first_day
        while day <= entry.last_day:
            # A weekend inside a spell is normal; only weekdays outside the window are reported.
            if day.weekday() < 5:
                column = column_of_day.get(day)
                if column is None:
                    skipped.append((entry.name, day))
                else:
                    ws.cell(
                        row=row_of_name[entry.name], column=column, value=entry.code
                    )
            day = date.fromordinal(day.toordinal() + 1)
    return skipped


@beartype
def _add_conditional_formats(
    *, ws: Worksheet, last_column: int, last_name_row: int
) -> None:
    """Colour L, W and holiday columns, mark today, and draw a line before each Monday."""
    first, last = get_column_letter(FIRST_DAY_COLUMN), get_column_letter(last_column)
    grid = f"{first}{TrackerRows.FIRST_NAME}:{last}{last_name_row}"
    holiday_row = f"{first}{TrackerRows.HOLIDAY}:{last}{TrackerRows.HOLIDAY}"
    date_row = f"{first}{TrackerRows.DATE}:{last}{TrackerRows.DATE}"

    for code in ("L", "W"):
        background, foreground = CODE_COLORS[code]
        rule = FormulaRule(
            formula=[f'{first}{TrackerRows.FIRST_NAME}="{code}"'],
            fill=solid_fill(color=background),
            font=Font(color=foreground, bold=True),
        )
        ws.conditional_formatting.add(range_string=grid, cfRule=rule)

    holiday_cell = f'{first}{TrackerRows.HOLIDAY}<>""'
    ws.conditional_formatting.add(
        range_string=holiday_row,
        cfRule=FormulaRule(
            formula=[holiday_cell], fill=solid_fill(color=CODE_COLORS["H"][0])
        ),
    )
    ws.conditional_formatting.add(
        range_string=grid,
        cfRule=FormulaRule(
            formula=[f'{first}${TrackerRows.HOLIDAY}<>""'],
            fill=solid_fill(color=Palette.HOLIDAY_COLUMN),
        ),
    )

    today = f"{first}${TrackerRows.DATE}=TODAY()"
    ws.conditional_formatting.add(
        range_string=date_row,
        cfRule=FormulaRule(
            formula=[today],
            fill=solid_fill(color=Palette.ACCENT),
            font=Font(color="FFFFFF", bold=True),
        ),
    )
    ws.conditional_formatting.add(
        range_string=grid,
        cfRule=FormulaRule(formula=[today], fill=solid_fill(color=Palette.ACCENT_SOFT)),
    )

    week_start = f"WEEKDAY({first}${TrackerRows.DATE},2)=1"
    ws.conditional_formatting.add(
        range_string=f"{first}{TrackerRows.MONTH}:{last}{last_name_row + 2}",
        cfRule=FormulaRule(
            formula=[week_start], border=Border(left=thin_side(color=Palette.DIVIDER))
        ),
    )


@beartype
def _add_validation(*, ws: Worksheet, last_column: int, last_name_row: int) -> None:
    """Limit the day cells to L or W so a typo cannot slip into the counts."""
    validation = DataValidation(
        type="list",
        formula1='"L,W"',
        allow_blank=True,
        showErrorMessage=True,
        errorTitle="Leave tracker",
        error="Type L for personal leave or W for work from home.",
    )
    ws.add_data_validation(validation)
    first, last = get_column_letter(FIRST_DAY_COLUMN), get_column_letter(last_column)
    validation.add(f"{first}{TrackerRows.FIRST_NAME}:{last}{last_name_row}")


@beartype
def _write_notes(*, ws: Worksheet, config: Config, row: int) -> None:
    """Write the holiday-source line, the default notes and the config's own notes under the grid."""
    sources = sorted({holiday.source for holiday in config.holidays if holiday.source})
    lines = [("Notes", True)]
    if sources:
        lines.append(
            (
                f"Holidays: {'; '.join(sources)}. Holidays on a weekend are listed but not shown on the grid.",
                False,
            )
        )
    lines.extend((text, False) for text in (*config.notes, *DEFAULT_NOTES))

    for offset, (text, is_heading) in enumerate(lines):
        cell = ws.cell(row=row + offset, column=2, value=text)
        cell.font = make_font(
            size=9, bold=is_heading, color=Palette.INK if is_heading else Palette.MUTED
        )
