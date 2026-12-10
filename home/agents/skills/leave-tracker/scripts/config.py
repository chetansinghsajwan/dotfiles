"""Reads and checks the leave tracker config file.

The config holds everything that changes between trackers (team, window,
holidays, leave entries), so the builder itself never edits data.

Example:
    >>> config = parse_config(raw={"names": ["Asha"], "start": "2026-12-01", "end": "2026-12-31"})
    >>> (config.names, config.start.isoformat())
    (('Asha',), '2026-12-01')
"""

import json
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from beartype import beartype

ENTRY_CODES = ("L", "W")


@dataclass(frozen=True)
class Holiday:
    """One public holiday on the Holidays sheet."""

    day: date
    name: str
    kind: str
    source: str


@dataclass(frozen=True)
class Entry:
    """One spell of leave (L) or work from home (W), first to last day inclusive."""

    name: str
    code: str
    first_day: date
    last_day: date


@dataclass(frozen=True)
class Config:
    """Everything a tracker is built from."""

    title: str
    names: tuple[str, ...]
    start: date
    end: date
    holidays: tuple[Holiday, ...]
    entries: tuple[Entry, ...]
    notes: tuple[str, ...]


@beartype
def working_days(*, start: date, end: date) -> list[date]:
    """List the Monday to Friday dates from `start` to `end`, both inclusive.

    The tracker shows no weekends, so its columns are exactly these dates.

    Args:
        start: First date of the window.
        end: Last date of the window.

    Example:
        >>> [d.isoformat() for d in working_days(start=date(2026, 12, 3), end=date(2026, 12, 8))]
        ['2026-12-03', '2026-12-04', '2026-12-07', '2026-12-08']
    """
    days: list[date] = []
    day = start
    while day <= end:
        if day.weekday() < 5:
            days.append(day)
        day += timedelta(days=1)
    return days


@beartype
def parse_config(*, raw: dict[str, Any]) -> Config:
    """Turn the decoded JSON into a checked `Config`.

    Args:
        raw: The decoded config file.

    Raises:
        ValueError: If a key is missing, a date is not ISO, a name is unknown,
            a code is not L or W, or a spell ends before it starts.

    Example:
        >>> parse_config(raw={"names": [], "start": "2026-12-01", "end": "2026-12-31"})
        Traceback (most recent call last):
            ...
        ValueError: config "names" must list at least one team member
    """
    names = tuple(raw.get("names", []))
    if not names:
        raise ValueError('config "names" must list at least one team member')

    start = date.fromisoformat(raw["start"])
    end = date.fromisoformat(raw["end"])
    if end < start:
        raise ValueError(f'config "end" {end} is before "start" {start}')

    holidays = tuple(
        Holiday(
            day=date.fromisoformat(item["date"]),
            name=item["name"],
            kind=item.get("type", ""),
            source=item.get("source", ""),
        )
        for item in raw.get("holidays", [])
    )

    entries: list[Entry] = []
    for item in raw.get("entries", []):
        entry = Entry(
            name=item["name"],
            code=item["code"],
            first_day=date.fromisoformat(item["from"]),
            last_day=date.fromisoformat(item["to"]),
        )
        if entry.name not in names:
            raise ValueError(f'entry for "{entry.name}": not in config "names"')
        if entry.code not in ENTRY_CODES:
            raise ValueError(
                f'entry for "{entry.name}": code "{entry.code}" must be L or W'
            )
        if entry.last_day < entry.first_day:
            raise ValueError(f'entry for "{entry.name}": "to" is before "from"')
        entries.append(entry)

    return Config(
        title=raw.get("title", "Team leave tracker"),
        names=names,
        start=start,
        end=end,
        holidays=holidays,
        entries=tuple(entries),
        notes=tuple(raw.get("notes", [])),
    )


@beartype
def load_config(*, path: Path) -> Config:
    """Read a config file from disk.

    Args:
        path: Path of the JSON config.

    Raises:
        ValueError: As `parse_config`.
        OSError: If the file cannot be read.
    """
    return parse_config(raw=json.loads(path.read_text(encoding="utf-8")))
