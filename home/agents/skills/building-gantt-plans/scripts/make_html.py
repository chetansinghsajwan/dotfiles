"""Builds the single-file HTML plan from the JSON the workbook generator writes (plan_export.py).

Usage: python make_html.py PLAN.json [PLAN.json ...]. Writes PLAN.html next to each JSON file.
"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent

for arg in sys.argv[1:]:
    source = Path(arg)
    data = json.loads(source.read_text())
    html = (
        (HERE / "plan_view_template.html")
        .read_text()
        .replace("/*DATA*/null", json.dumps(data), 1)
    )
    out = source.with_suffix(".html")
    out.write_text(html)
    print("wrote", out)
