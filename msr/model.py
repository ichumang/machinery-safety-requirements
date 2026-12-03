"""Loads the YAML model into one indexed structure.

Requirement modules (STK, SYS, SAF, SUP) become requirement objects with attributes and typed
links, like objects in DOORS formal modules. Hazards, measures, safety functions, verification
cases, EHSR items and change requests are indexed by ID so that checks, reports and exports work on
the same data.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

MODULES = ("STK", "SYS", "SAF", "SUP")


@dataclass
class Requirement:
    id: str
    module: str
    text: str
    attrs: dict
    links: dict[str, list[str]] = field(default_factory=dict)

    def get(self, key, default=None):
        return self.attrs.get(key, default)


@dataclass
class Model:
    root: Path
    machine: dict
    method: dict
    modules: dict[str, dict]
    requirements: dict[str, Requirement]
    hazards: dict[str, dict]
    measures: dict[str, dict]
    safety_functions: dict[str, dict]
    machine_protection: list[str]
    verification: dict[str, dict]
    ehsr: dict[str, dict]
    standards: list[dict]
    baselines: dict[str, dict]
    change_requests: dict[str, dict]
    duplicates: list[str] = field(default_factory=list)

    # ----- derived relations -------------------------------------------------------------------
    def verified_by(self, req_id: str) -> list[str]:
        return [v for v, c in self.verification.items() if req_id in c.get("verifies", [])]

    def implements(self, req_id: str) -> list[str]:
        """Measures implemented by a requirement."""
        return [m for m, d in self.measures.items() if req_id in d.get("implemented_by", [])]

    def realises(self, req_id: str) -> list[str]:
        return [s for s, d in self.safety_functions.items() if req_id in d.get("requirements", [])]

    def addressing(self, ehsr_id: str) -> list[str]:
        return [r.id for r in self.requirements.values() if ehsr_id in r.get("ehsr", [])]

    def satisfied_by(self, stk_id: str) -> list[str]:
        return [r.id for r in self.requirements.values() if stk_id in r.links.get("satisfies", [])]

    def refined_by(self, sys_id: str) -> list[str]:
        return [r.id for r in self.requirements.values() if sys_id in r.links.get("refines", [])]

    def current_baseline(self) -> dict:
        return list(self.baselines.values())[-1]


def _read(path: Path):
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def load(root: Path | str = ".") -> Model:
    root = Path(root)
    m = root / "model"
    seen: dict[str, str] = {}
    duplicates: list[str] = []

    def register(obj_id: str, where: str) -> None:
        if obj_id in seen:
            duplicates.append(f"{obj_id} ({seen[obj_id]} and {where})")
        seen[obj_id] = where

    modules, requirements = {}, {}
    for name in MODULES:
        doc = _read(m / "requirements" / f"{name}.yaml")
        modules[name] = {k: v for k, v in doc.items() if k != "objects"}
        defaults = doc.get("defaults", {})
        for o in doc["objects"]:
            attrs = {**defaults, **{k: v for k, v in o.items() if k not in ("id", "text", "links")}}
            register(o["id"], name)
            requirements[o["id"]] = Requirement(o["id"], name, o["text"], attrs, o.get("links", {}) or {})

    hazards, measures = {}, {}
    for h in _read(m / "hazards.yaml")["hazards"]:
        register(h["id"], "hazards")
        hazards[h["id"]] = h
        for mea in h.get("measures", []):
            register(mea["id"], "measures")
            measures[mea["id"]] = {**mea, "hazard": h["id"]}

    sf_doc = _read(m / "safety_functions.yaml")
    safety_functions = {}
    for s in sf_doc["safety_functions"]:
        register(s["id"], "safety functions")
        safety_functions[s["id"]] = s

    verification = {}
    for c in _read(m / "verification.yaml")["cases"]:
        register(c["id"], "verification")
        verification[c["id"]] = {"status": "planned", **c}

    ehsr = {}
    for i in _read(m / "ehsr.yaml")["items"]:
        a = i.get("applicable")
        if isinstance(a, bool):  # YAML 1.1 reads yes/no as booleans
            i["applicable"] = "yes" if a else "no"
        ehsr[str(i["id"])] = i
    changes = _read(m / "changes.yaml")
    return Model(
        root=root,
        machine=_read(m / "machine.yaml"),
        method=_read(m / "risk_method.yaml"),
        modules=modules,
        requirements=requirements,
        hazards=hazards,
        measures=measures,
        safety_functions=safety_functions,
        machine_protection=sf_doc.get("machine_protection", []),
        verification=verification,
        ehsr=ehsr,
        standards=_read(m / "standards.yaml")["standards"],
        baselines={b["id"]: b for b in changes["baselines"]},
        change_requests={c["id"]: c for c in changes["change_requests"]},
        duplicates=duplicates,
    )
