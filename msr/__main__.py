"""Command line: python -m msr check | docs | export | all"""

from __future__ import annotations

import sys
from pathlib import Path

from . import checks, csv_export, reqif_export, report
from .model import load


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "all"
    root = Path(argv[2]) if len(argv) > 2 else Path(".")
    if cmd not in ("check", "docs", "export", "all"):
        print("usage: python -m msr check|docs|export|all [ROOT]")
        return 2
    m = load(root)
    findings = checks.run(m)
    s = checks.summary(m, findings)
    for x in findings:
        print(f"{x.severity.upper():7} {x.rule} {x.object}: {x.message}")
    print(f"model: {sum(s['requirements'].values())} requirements, {s['hazards']} hazards, "
          f"{s['measures']} measures, {s['safety_functions']} safety functions, "
          f"{s['verification_cases']} verification cases - {s['errors']} errors, {s['warnings']} warnings")
    if cmd in ("docs", "all"):
        for p in report.write_all(m, findings, root / "docs" / "generated"):
            print(f"wrote {p.relative_to(root)}")
    if cmd in ("export", "all"):
        p = reqif_export.write(m, root / "exports" / "sps-800.reqif")
        print(f"wrote {p.relative_to(root)}")
        for p in csv_export.write(m, root / "exports" / "csv"):
            print(f"wrote {p.relative_to(root)}")
    return 1 if s["errors"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
