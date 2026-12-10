"""Shared look of the leave tracker: palette, fonts, fills and alignments.

Kept apart from the sheet builders so a design change touches one file.

Example:
    >>> make_font(size=10, bold=True).bold
    True
"""

from beartype import beartype
from openpyxl.styles import Alignment, Font, PatternFill, Side

FONT_NAME = "Segoe UI"


class Palette:
    """Hex colours (no leading `#`) used across both sheets."""

    INK = "1F2937"
    MUTED = "6B7280"
    LINE = "E5E7EB"
    DIVIDER = "D1D5DB"
    BAND = "F9FAFB"
    ACCENT = "4F46E5"
    ACCENT_SOFT = "EEF2FF"
    HOLIDAY_COLUMN = "FFFBEB"


# Each code maps to its (background, text) colours: H holiday, L leave, W work from home.
CODE_COLORS: dict[str, tuple[str, str]] = {
    "H": ("FEF3C7", "B45309"),
    "L": ("FEE2E2", "B91C1C"),
    "W": ("DBEAFE", "1D4ED8"),
}

CENTER = Alignment(horizontal="center", vertical="center")
LEFT = Alignment(horizontal="left", vertical="center", indent=1)


@beartype
def solid_fill(*, color: str) -> PatternFill:
    """Return a solid fill of one colour.

    Args:
        color: Hex colour without `#`.

    Example:
        >>> solid_fill(color="FFFFFF").fill_type
        'solid'
    """
    return PatternFill(fill_type="solid", start_color=color, end_color=color)


@beartype
def make_font(*, size: int = 10, bold: bool = False, color: str = Palette.INK) -> Font:
    """Return a font in the tracker's typeface.

    Args:
        size: Point size.
        bold: Whether the text is bold.
        color: Hex colour without `#`.

    Example:
        >>> make_font(size=9, color=Palette.MUTED).sz
        9.0
    """
    return Font(name=FONT_NAME, size=size, bold=bold, color=color)


@beartype
def thin_side(*, color: str = Palette.LINE) -> Side:
    """Return a thin border side.

    Args:
        color: Hex colour without `#`.

    Example:
        >>> thin_side().style
        'thin'
    """
    return Side(style="thin", color=color)
