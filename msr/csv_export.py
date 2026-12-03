"""CSV exports: one file per requirement module (attribute import into a requirements tool's
spreadsheet importer) and one file with all typed links (source, link type, target)."""

from __future__ import annotations

import csv
from pathlib import Path

from .model import MODULES, Model

COLUMNS = ["ID", "Text", "Type", "Status", "Safety related", "Verification method", "Allocation",
           "EHSR", "Legal basis", "Baseline", "Change request"]


def write(m: Model, out: Path) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for mod in MODULES:
        p = out / f"{mod}.csv"
        with p.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(COLUMNS)
            for r in (x for x in m.requirements.values() if x.module == mod):
                w.writerow([r.id, r.text, r.get("type"), r.get("status"), "yes" if r.get("safety") else "no",
                            r.get("verification", ""), r.get("allocation", ""), " ".join(r.get("ehsr", [])),
                            " ".join(r.get("legal", [])), r.get("baseline"), r.get("cr", "")])
        paths.append(p)
    p = out / "links.csv"
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Source", "Link type", "Target"])
        for r in m.requirements.values():
            for kind, targets in r.links.items():
                for t in targets:
                    w.writerow([r.id, kind, t])
        for mid, mea in m.measures.items():
            w.writerow([mid, "mitigates", mea["hazard"]])
            for t in mea["implemented_by"]:
                w.writerow([t, "implements", mid])
        for sid, s in m.safety_functions.items():
            for t in s["requirements"]:
                w.writerow([t, "realises", sid])
        for vid, c in m.verification.items():
            for t in c["verifies"]:
                w.writerow([vid, "verifies", t])
    paths.append(p)
    return paths
