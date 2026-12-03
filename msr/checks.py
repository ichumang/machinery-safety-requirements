"""Consistency and quality rules for the model.

Each rule has an ID and a severity. Errors fail `make check` (and CI); warnings are reported.
The rules encode what a reviewer of a risk assessment and a requirements specification would check
by hand: complete links, no orphans, every risk reduced in the right order, every requirement
verifiable and verified, every applicable EHSR addressed, every change traceable.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .model import MODULES, Model
from .risk import plr, risk_class, risk_level

ID_PATTERNS = {
    "STK": r"STK-\d{2}", "SYS": r"SYS-\d{3}", "SAF": r"SAF-\d{3}", "SUP": r"SUP-\d{2}",
    "HAZ": r"HAZ-\d{2}", "MEA": r"MEA-\d{2}", "SF": r"SF-\d{2}", "VER": r"VER-\d{2}", "CR": r"CR-\d{3}",
}
TYPES = {"functional", "performance", "constraint", "information"}
METHODS = {"test", "inspection", "analysis", "review"}
STATUSES = {"draft", "reviewed", "approved"}
VER_STATUSES = {"planned", "passed", "failed"}
# Words that make a requirement unverifiable or ambiguous (cf. INCOSE Guide to Writing Requirements).
WEAK_WORDS = ["adequate", "appropriate", "sufficient", "suitable", "user-friendly", "easy", "easily",
              "quickly", "fast", "as far as possible", "if possible", "as required", "etc", "and/or",
              "minimise", "minimize", "maximise", "maximize", "normally", "usually", "some", "several",
              "should", "may", "tbd", "approximately"]
EARS = [("event", re.compile(r"^When [^,]+, ")), ("state", re.compile(r"^While [^,]+, ")),
        ("unwanted", re.compile(r"^If [^,]+(?:, [^,]+)*, then ")), ("optional", re.compile(r"^Where [^,]+, "))]


# Allowed keys per object kind. An unknown key is usually a typo or a YAML flow mapping split at a
# comma ({text: a, b} reads as text "a" plus an empty key "b"), so it is an error (rule C18).
KEYS = {
    "requirement": {"type", "status", "safety", "verification", "allocation", "ehsr", "legal", "baseline",
                    "cr", "history", "rationale", "source", "annex_xi"},
    "hazard": {"id", "title", "group", "phases", "assemblies", "situation", "harm", "before", "measures",
               "after", "justification"},
    "measure": {"id", "step", "text", "implemented_by", "safety_function", "hazard"},
    "verification": {"id", "title", "method", "verifies", "acceptance", "status"},
    "ehsr": {"id", "title", "applicable", "justification", "covered_by", "note"},
}


@dataclass(frozen=True)
class Finding:
    rule: str
    severity: str  # "error" | "warning"
    object: str
    message: str


def ears_pattern(text: str) -> str:
    for name, rx in EARS:
        if rx.match(text):
            return name
    if re.match(r"^(When|While|If|Where)\b", text):
        return "malformed"
    return "ubiquitous"


def weak_words(text: str) -> list[str]:
    t = text.lower()
    return [w for w in WEAK_WORDS if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", t)]


def run(m: Model) -> list[Finding]:
    f: list[Finding] = []

    def err(rule, obj, msg):
        f.append(Finding(rule, "error", obj, msg))

    def warn(rule, obj, msg):
        f.append(Finding(rule, "warning", obj, msg))

    # C18 schema: unknown or empty keys -------------------------------------------------------------
    def keys(kind, oid, d):
        for k, v in d.items():
            if k not in KEYS[kind]:
                err("C18", oid, f"unknown key '{k}' (typo, or a comma inside an unquoted flow-mapping value?)")
            elif v is None:
                err("C18", oid, f"key '{k}' has no value")
    for r in m.requirements.values():
        keys("requirement", r.id, r.attrs)
    for hid, h in m.hazards.items():
        keys("hazard", hid, h)
    for mid, mea in m.measures.items():
        keys("measure", mid, mea)
    for vid, c in m.verification.items():
        keys("verification", vid, c)
    for eid, e in m.ehsr.items():
        keys("ehsr", eid, e)

    # C01 identifiers -------------------------------------------------------------------------------
    for d in m.duplicates:
        err("C01", d.split()[0], f"duplicate identifier: {d}")
    for r in m.requirements.values():
        if not re.fullmatch(ID_PATTERNS[r.module], r.id):
            err("C01", r.id, f"identifier does not match {ID_PATTERNS[r.module]}")
    for kind, ids in (("HAZ", m.hazards), ("MEA", m.measures), ("SF", m.safety_functions),
                      ("VER", m.verification), ("CR", m.change_requests)):
        for i in ids:
            if not re.fullmatch(ID_PATTERNS[kind], i):
                err("C01", i, f"identifier does not match {ID_PATTERNS[kind]}")

    # C02 link targets and link types ---------------------------------------------------------------
    allowed = {"satisfies": ("SYS", "STK"), "refines": ("SAF", "SYS")}
    for r in m.requirements.values():
        for ltype, targets in r.links.items():
            if ltype not in allowed:
                err("C02", r.id, f"unknown link type '{ltype}'")
                continue
            src_mod, tgt_mod = allowed[ltype]
            if r.module != src_mod:
                err("C02", r.id, f"link type '{ltype}' is only allowed from {src_mod}")
            for t in targets:
                if t not in m.requirements or m.requirements[t].module != tgt_mod:
                    err("C02", r.id, f"'{ltype}' target {t} is not an existing {tgt_mod} object")
        for e in r.get("ehsr", []):
            if e not in m.ehsr:
                err("C02", r.id, f"EHSR {e} is not in model/ehsr.yaml")
        if r.get("cr") and r.get("cr") not in m.change_requests:
            err("C02", r.id, f"change request {r.get('cr')} does not exist")
        if r.get("baseline") not in m.baselines:
            err("C02", r.id, f"baseline {r.get('baseline')} does not exist")
    for mid, mea in m.measures.items():
        for t in mea.get("implemented_by", []):
            if t not in m.requirements:
                err("C02", mid, f"implemented_by target {t} does not exist")
        sf = mea.get("safety_function")
        if sf and sf not in m.safety_functions:
            err("C02", mid, f"safety function {sf} does not exist")
    for sid, s in m.safety_functions.items():
        for t in s.get("requirements", []):
            if t not in m.requirements or m.requirements[t].module != "SAF":
                err("C02", sid, f"requirement {t} is not an existing SAF object")
    for vid, c in m.verification.items():
        for t in c.get("verifies", []):
            if t not in m.requirements:
                err("C02", vid, f"verifies {t}, which does not exist")
            elif m.requirements[t].module == "STK":
                err("C02", vid, "stakeholder requirements are validated via SYS/SAF, not verified directly")

    # C03/C04 requirement wording ------------------------------------------------------------------
    for r in m.requirements.values():
        n = len(re.findall(r"\bshall\b", r.text))
        if n != 1:
            err("C03", r.id, f"text contains {n} 'shall' - one requirement per object")
        if not r.text.endswith("."):
            err("C03", r.id, "text does not end with a full stop")
        for w in weak_words(r.text):
            err("C03", r.id, f"weak or ambiguous word '{w}'")
        if ears_pattern(r.text) == "malformed":
            err("C04", r.id, "starts like an EARS pattern but the clause structure is incomplete")
        if r.get("type") not in TYPES:
            err("C04", r.id, f"type '{r.get('type')}' not in {sorted(TYPES)}")
        if r.get("status") not in STATUSES:
            err("C04", r.id, f"status '{r.get('status')}' not in {sorted(STATUSES)}")

    # C05 verification of SYS/SAF/SUP -------------------------------------------------------------
    for r in m.requirements.values():
        if r.module == "STK":
            continue
        if r.get("verification") not in METHODS:
            err("C05", r.id, f"verification method '{r.get('verification')}' not in {sorted(METHODS)}")
        if not m.verified_by(r.id):
            err("C05", r.id, "not verified by any verification case")

    # C06..C09 hazards and risk reduction -----------------------------------------------------------
    rng = {"S": m.method["severity"], "Fr": m.method["exposure"], "Pr": m.method["probability"],
           "Av": m.method["avoidance"]}
    for hid, h in m.hazards.items():
        ok = True
        for when in ("before", "after"):
            p = h.get(when) or {}
            for k, allowed_values in rng.items():
                if p.get(k) not in allowed_values:
                    err("C06", hid, f"{when}.{k}={p.get(k)} not defined in the risk method")
                    ok = False
        if not ok:
            continue
        before, after = risk_level(h["before"], m.method), risk_level(h["after"], m.method)
        if h["after"]["S"] > h["before"]["S"] or risk_class(h["after"]) > risk_class(h["before"]):
            err("C06", hid, "risk after measures is higher than before")
        meas = h.get("measures", [])
        if before in ("M", "H") and not meas:
            err("C07", hid, f"risk {before} before measures but no measure")
        if after == "H":
            err("C08", hid, "risk after measures is still H (not acceptable)")
        if after == "M" and not h.get("justification"):
            err("C08", hid, "risk after measures is M - justification (state of the art) required")
        if before == "H" and not any(x["step"] in (1, 2) for x in meas):
            err("C09", hid, "risk H reduced by information only - step 1 or 2 measure required")
        if before == after and h["before"] == h["after"] and before != "L":
            warn("C09", hid, "measures do not change the estimated risk")

    # C10 measures implemented ----------------------------------------------------------------------
    for mid, mea in m.measures.items():
        if mea.get("step") not in (1, 2, 3):
            err("C10", mid, f"step {mea.get('step')} is not 1, 2 or 3")
        if not mea.get("implemented_by"):
            err("C10", mid, "measure not implemented by any requirement")

    # C11 safety functions --------------------------------------------------------------------------
    for sid, s in m.safety_functions.items():
        g = s["risk_graph"]
        computed = plr(g["S"], g["F"], g["P"])
        if computed != s["plr"]:
            err("C11", sid, f"stated PLr {s['plr']} but risk graph S{g['S']} F{g['F']} P{g['P']} gives {computed}")
        if not any(x.get("safety_function") == sid for x in m.measures.values()):
            err("C11", sid, "not referenced by any measure of the risk assessment")
        reqs = s.get("requirements", [])
        if not any(re.search(rf"performance level {s['plr']}\b", m.requirements[r].text)
                   for r in reqs if r in m.requirements):
            err("C11", sid, f"no requirement states performance level {s['plr']}")
        if not any(m.verified_by(r) for r in reqs):
            err("C11", sid, "no verification case for its requirements")

    # C12 EHSR ----------------------------------------------------------------------------------------
    for eid, e in m.ehsr.items():
        a = e.get("applicable")
        if a == "yes" and not (m.addressing(eid) or e.get("covered_by")):
            err("C12", eid, "applicable EHSR not addressed by any requirement")
        if a == "no":
            if not e.get("justification"):
                err("C12", eid, "not applicable without justification")
            if m.addressing(eid):
                err("C12", eid, f"marked not applicable but addressed by {', '.join(m.addressing(eid))}")
        if a not in ("yes", "no", "general"):
            err("C12", eid, f"applicable must be yes, no or general, not {a}")

    # C13 stakeholder coverage ------------------------------------------------------------------------
    for r in m.requirements.values():
        if r.module == "STK" and not m.satisfied_by(r.id):
            err("C13", r.id, "stakeholder requirement not satisfied by any system requirement")
        if r.module == "SYS" and not r.links.get("satisfies"):
            err("C13", r.id, "system requirement satisfies no stakeholder requirement")

    # C14 orphans -------------------------------------------------------------------------------------
    for r in m.requirements.values():
        if r.module in ("SAF", "SUP"):
            if not (m.implements(r.id) or m.realises(r.id) or r.get("ehsr") or r.get("legal")
                    or r.links.get("refines")):
                err("C14", r.id, "orphan - traces to no measure, safety function, EHSR, legal basis or system requirement")

    # C15 change management ---------------------------------------------------------------------------
    for cid, c in m.change_requests.items():
        listed = set(c["impact"].get("new_objects", [])) | set(c["impact"].get("changed_objects", []))
        for o in listed:
            if o not in m.requirements and o not in m.verification:
                err("C15", cid, f"lists {o}, which does not exist")
        for h in c["impact"].get("hazards", []) + c["impact"].get("risk_re_estimated", []):
            if h not in m.hazards:
                err("C15", cid, f"lists hazard {h}, which does not exist")
        for r in m.requirements.values():
            if r.get("cr") == cid and r.id not in listed:
                err("C15", r.id, f"marked as changed by {cid} but not listed in its impact analysis")
    for r in m.requirements.values():
        if r.get("history") and not r.get("cr"):
            err("C15", r.id, "has history but no change request")

    # C16 verification cases --------------------------------------------------------------------------
    for vid, c in m.verification.items():
        if not c.get("acceptance"):
            err("C16", vid, "no acceptance criterion")
        if c.get("method") not in METHODS:
            err("C16", vid, f"method '{c.get('method')}' not in {sorted(METHODS)}")
        if c.get("status") not in VER_STATUSES:
            err("C16", vid, f"status '{c.get('status')}' not in {sorted(VER_STATUSES)}")
        if not c.get("verifies"):
            err("C16", vid, "verifies nothing")

    # C17 supplier requirements -----------------------------------------------------------------------
    for r in m.requirements.values():
        if r.module == "SUP" and not r.get("annex_xi"):
            err("C17", r.id, "supplier requirement without Annex XI content item")

    return f


def summary(m: Model, findings: list[Finding]) -> dict:
    reqs = list(m.requirements.values())
    return {
        "requirements": {mod: sum(1 for r in reqs if r.module == mod) for mod in MODULES},
        "hazards": len(m.hazards),
        "measures": len(m.measures),
        "safety_functions": len(m.safety_functions),
        "verification_cases": len(m.verification),
        "ears": {p: sum(1 for r in reqs if ears_pattern(r.text) == p)
                 for p in ("ubiquitous", "event", "state", "unwanted", "optional")},
        "errors": sum(1 for x in findings if x.severity == "error"),
        "warnings": sum(1 for x in findings if x.severity == "warning"),
    }
