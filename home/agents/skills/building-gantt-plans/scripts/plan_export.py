"""Exports the plan data as JSON for the HTML plan (make_html.py). The workbook generator calls it with its own constants."""

import datetime
import json


def _weekdays(first, last):
    d = first
    while d <= last:
        if d.weekday() < 5:
            yield d.isoformat()
        d += datetime.timedelta(days=1)


def write_json(path, c):
    """`c` holds the generator's values: name, rows, phases, phase_days, resources, hours, initials, colors, start, public_holidays,
    wfh, optional (days, min, why), pre_setup, assumptions, activity (function), task_assume. Optional: subtitle (text),
    optional_task_rules ({task: {"fixed": days} or {"minus": n, "min": days}}: the task's days while its optional phase is On),
    overrun_ok (task titles exempt from the overrun check), leave ([(person, date)]), changes (list of dicts) and
    windows ({person: (joins, leaves)}), written only when set."""
    rules, overrun_ok = c.get("optional_task_rules", {}), set(c.get("overrun_ok", ()))
    phases = []
    for label, typ, kind in c["phases"]:
        optional = label in c["optional"]
        tasks = []
        for ph, task, days, off, who, desc in c["rows"]:
            if ph != label:
                continue
            t = {
                "title": task,
                "who": who or "",
                "days": days,
                "phaseDay": off,
                "activity": c["activity"](label, task),
                "desc": desc or "",
                "assume": c["task_assume"].get(task, ""),
            }
            if task in rules:
                t["rule"] = rules[task]
            if task in overrun_ok:
                t["overrunOk"] = True
            tasks.append(t)
        phases.append(
            {
                "label": label,
                "type": typ,
                "kind": kind,
                "days": c["phase_days"][label],
                "optional": optional,
                "tasks": tasks,
            }
        )
    names = [r[0] for r in c["resources"]]
    marks = {n: {} for n in names}
    for n in names:
        for d in c["public_holidays"]:
            marks[n][d.isoformat()] = "H"
        for who, d in c.get("leave", []):
            if who == n:
                marks[n][d.isoformat()] = "L"
        for who, a, b in c["wfh"]:
            if who == n:
                for iso in _weekdays(a, b):
                    marks[n].setdefault(iso, "W")
    data = {
        "name": c["name"],
        "start": c["start"].isoformat(),
        "preSetup": c["pre_setup"],
        "assumptions": list(c["assumptions"]),
        "colors": c["colors"],
        "resources": [
            {
                "name": n,
                "role": role,
                "reliance": rel,
                "hours": c["hours"][n],
                "initial": c["initials"].get(n, ""),
            }
            for n, role, rel, _a, _n in c["resources"]
        ],
        "optional": {
            k: {
                "days": v,
                "min": c["optional"][k]["min"],
                "why": c["optional"][k]["why"],
            }
            for k, v in ((k, c["optional"][k]["days"]) for k in c["optional"])
        },
        "phases": phases,
        "marks": marks,
    }
    if c.get("subtitle"):
        data["subtitle"] = c["subtitle"]
    to_iso = lambda d: d.isoformat() if d else None
    if c.get("changes"):
        data["changes"] = [
            {**ch, "date": to_iso(ch["date"]), "end": to_iso(ch.get("end"))}
            for ch in c["changes"]
        ]
    if c.get("windows"):
        data["windows"] = {
            n: {"joins": to_iso(a), "leaves": to_iso(b)}
            for n, (a, b) in c["windows"].items()
        }
    with open(path, "w") as f:
        json.dump(data, f, indent=1)
