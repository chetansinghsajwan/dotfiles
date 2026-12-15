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
class Person:
    """One team member: the name entries refer to, plus the optional business, role and name colour."""

    name: str
    business: str = ""
    role: str = ""
    color: str = ""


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
    people: tuple[Person, ...]
    start: date
    end: date
    holidays: tuple[Holiday, ...]
    entries: tuple[Entry, ...]
    notes: tuple[str, ...]
    team_business: str = ""

    @property
    def names(self) -> tuple[str, ...]:
        """The team members' names, in row order."""
        return tuple(person.name for person in self.people)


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
def _parse_person(
    *, item: str | dict[str, Any], business_colors: dict[str, str]
) -> Person:
    """Turn one `names` item, a plain name or an object, into a `Person`.

    The name colour comes from `business_colors` by the person's business, so a whole
    business shares one colour; a person with no entry there keeps the default ink.

    Example:
        >>> _parse_person(item="Asha", business_colors={})
        Person(name='Asha', business='', role='', color='')
        >>> _parse_person(item={"name": "Jo", "business": "Acme", "role": "PoC"}, business_colors={"Acme": "0F766E"}).color
        '0F766E'
    """
    if isinstance(item, str):
        return Person(name=item)
    business = item.get("business", "")
    return Person(
        name=item["name"],
        business=business,
        role=item.get("role", ""),
        color=business_colors.get(business, ""),
    )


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
    business_colors = raw.get("business_colors", {})
    people = tuple(
        _parse_person(item=item, business_colors=business_colors)
        for item in raw.get("names", [])
    )
    if not people:
        raise ValueError('config "names" must list at least one team member')
    names = tuple(person.name for person in people)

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
        people=people,
        start=start,
        end=end,
        holidays=holidays,
        entries=tuple(entries),
        notes=tuple(raw.get("notes", [])),
        team_business=raw.get("team_business", ""),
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
