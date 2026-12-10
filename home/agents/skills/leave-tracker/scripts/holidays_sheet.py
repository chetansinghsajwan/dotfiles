"""The Holidays sheet: the public-holiday list the tracker's holiday row reads.

Example:
    >>> DATE_RANGE
    'Holidays!$B$6:$B$80'
"""

from beartype import beartype
from openpyxl import Workbook
from openpyxl.styles import Border
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet
from style import CODE_COLORS, LEFT, Palette, make_font, solid_fill, thin_side

from config import Config

SHEET_NAME = "Holidays"
HEADER_ROW = 5
FIRST_ROW = 6
LAST_ROW = 80

# The tracker looks dates and names up in these ranges, so the sheet keeps its rows fixed.
DATE_RANGE = f"{SHEET_NAME}!$B${FIRST_ROW}:$B${LAST_ROW}"
NAME_RANGE = f"{SHEET_NAME}!$C${FIRST_ROW}:$C${LAST_ROW}"

COLUMN_WIDTHS = {1: 2, 2: 15, 3: 30, 4: 18, 5: 13, 6: 36}


@beartype
def build_holidays_sheet(*, wb: Workbook, config: Config) -> Worksheet:
    """Add the Holidays sheet, one row per holiday, with spare rows to type new ones.

    Args:
        wb: Workbook to add the sheet to.
        config: Tracker config; its holidays fill the rows.

    Raises:
        ValueError: If there are more holidays than the sheet has rows.

    Example:
        >>> from openpyxl import Workbook
        >>> from config import parse_config
        >>> config = parse_config(raw={"names": ["A"], "start": "2026-12-01", "end": "2026-12-31"})
        >>> build_holidays_sheet(wb=Workbook(), config=config).title
        'Holidays'
    """
    capacity = LAST_ROW - FIRST_ROW + 1
    if len(config.holidays) > capacity:
        raise ValueError(
            f"{len(config.holidays)} holidays do not fit in {capacity} rows"
        )

    ws = wb.create_sheet(title=SHEET_NAME)
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = CODE_COLORS["H"][1]
    for column, width in COLUMN_WIDTHS.items():
        ws.column_dimensions[get_column_letter(column)].width = width

    ws["B1"] = "Public holidays"
    ws["B1"].font = make_font(size=18, bold=True)
    ws.row_dimensions[1].height = 32
    ws["B2"] = (
        "Dates shown by name in the tracker's holiday row. Add a date and it appears there."
    )
    ws["B2"].font = make_font(size=9, color=Palette.MUTED)

    for column, header in zip(
        range(2, 7), ("Date", "Holiday", "Type", "Day", "Source"), strict=True
    ):
        cell = ws.cell(row=HEADER_ROW, column=column, value=header)
        cell.font = make_font(size=9, bold=True, color=Palette.MUTED)
        cell.fill = solid_fill(color=Palette.BAND)
        cell.alignment = LEFT
        cell.border = Border(bottom=thin_side(color=Palette.DIVIDER))
    ws.row_dimensions[HEADER_ROW].height = 22

    for row in range(FIRST_ROW, LAST_ROW + 1):
        index = row - FIRST_ROW
        holiday = config.holidays[index] if index < len(config.holidays) else None
        values = (
            holiday.day if holiday else None,
            holiday.name if holiday else None,
            holiday.kind if holiday else None,
            f'=IF(B{row}="","",TEXT(B{row},"dddd"))',
            holiday.source if holiday else None,
        )
        for column, value in zip(range(2, 7), values, strict=True):
            cell = ws.cell(row=row, column=column, value=value)
            cell.font = make_font(
                bold=column == 3, color=Palette.MUTED if column >= 5 else Palette.INK
            )
            cell.alignment = LEFT
            cell.border = Border(bottom=thin_side())
            if column == 2:
                cell.number_format = "dd mmm yyyy"
        ws.row_dimensions[row].height = 20

    ws.freeze_panes = "A6"
    return ws
