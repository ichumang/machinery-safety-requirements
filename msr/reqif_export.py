"""Exports the model as one ReqIF 1.2 file (OMG ReqIF, namespace .../20110401/reqif.xsd).

Specifications: one per requirement module, the risk assessment (hazards with their measures as
children), the safety functions and the verification plan. Relations: satisfies, refines,
implements (requirement -> measure), mitigates (measure -> hazard), realises (requirement ->
safety function), verifies (verification case -> requirement).

Identifiers and timestamps are derived from the model, so the same model gives the same file.
Attribute names follow the ReqIF Implementation Guide where one exists (ReqIF.ForeignID,
ReqIF.Text, ReqIF.Name, ReqIF.ChapterName).
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

from .model import MODULES, Model
from .risk import risk_class, risk_level

NS = "http://www.omg.org/spec/ReqIF/20110401/reqif.xsd"
XHTML = "http://www.w3.org/1999/xhtml"
ET.register_namespace("", NS)
ET.register_namespace("xhtml", XHTML)


def _q(tag: str) -> str:
    return f"{{{NS}}}{tag}"


def _sub(parent, tag, text=None, **attrs):
    e = ET.SubElement(parent, _q(tag), {k.replace("_", "-"): v for k, v in attrs.items()})
    if text is not None:
        e.text = text
    return e


def _ref(parent, wrapper: str, ref_tag: str, target: str):
    w = _sub(parent, wrapper)
    _sub(w, ref_tag, target)


ENUMS = {
    "Type": ["functional", "performance", "constraint", "information"],
    "Status": ["draft", "reviewed", "approved"],
    "Verification method": ["test", "inspection", "analysis", "review"],
    "Measure step": ["1 inherently safe design", "2 safeguarding", "3 information for use"],
    "Risk level": ["L", "M", "H"],
    "Verification status": ["planned", "passed", "failed"],
    "PLr": ["a", "b", "c", "d", "e"],
}
OBJECT_TYPES = {
    "Requirement": ["ReqIF.ForeignID", "ReqIF.Text", "Type", "Status", "Safety related", "Verification method",
                    "Allocation", "EHSR", "Legal basis", "Baseline", "Change request", "Rationale"],
    "Hazard": ["ReqIF.ForeignID", "ReqIF.Name", "ReqIF.Text", "Lifecycle phases", "Harm", "Risk before",
               "Risk level before", "Risk after", "Risk level after", "Justification"],
    "Measure": ["ReqIF.ForeignID", "ReqIF.Text", "Measure step"],
    "Safety function": ["ReqIF.ForeignID", "ReqIF.Name", "ReqIF.Text", "PLr", "Risk graph", "Category"],
    "Verification case": ["ReqIF.ForeignID", "ReqIF.Name", "ReqIF.Text", "Verification method",
                          "Verification status"],
}
RELATIONS = ["satisfies", "refines", "implements", "mitigates", "realises", "verifies"]


def _slug(s: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in s).strip("-")


def _kind(name: str) -> str:
    if name in ENUMS:
        return "ENUMERATION"
    if name == "ReqIF.Text":
        return "XHTML"
    if name == "Safety related":
        return "BOOLEAN"
    return "STRING"


def build(m: Model) -> ET.ElementTree:
    bl = m.current_baseline()
    ts = f"{bl['date']}T00:00:00Z"
    common = {"LAST-CHANGE": ts}

    root = ET.Element(_q("REQ-IF"))
    hdr = _sub(_sub(root, "THE-HEADER"), "REQ-IF-HEADER", IDENTIFIER=f"MSR-{_slug(m.machine['id'])}-{bl['id']}")
    _sub(hdr, "COMMENT", f"{m.machine['name']} - requirements and risk assessment, baseline {bl['id']}")
    _sub(hdr, "CREATION-TIME", ts)
    _sub(hdr, "REQ-IF-TOOL-ID", "msr (machinery-safety-requirements)")
    _sub(hdr, "REQ-IF-VERSION", "1.0")
    _sub(hdr, "SOURCE-TOOL-ID", "msr")
    _sub(hdr, "TITLE", f"{m.machine['name']} {bl['id']}")
    content = _sub(_sub(root, "CORE-CONTENT"), "REQ-IF-CONTENT")

    # datatypes
    dts = _sub(content, "DATATYPES")
    _sub(dts, "DATATYPE-DEFINITION-STRING", IDENTIFIER="DT-STRING", LONG_NAME="String", MAX_LENGTH="32000", **common)
    _sub(dts, "DATATYPE-DEFINITION-XHTML", IDENTIFIER="DT-XHTML", LONG_NAME="XHTML", **common)
    _sub(dts, "DATATYPE-DEFINITION-BOOLEAN", IDENTIFIER="DT-BOOLEAN", LONG_NAME="Boolean", **common)
    for enum, values in ENUMS.items():
        d = _sub(dts, "DATATYPE-DEFINITION-ENUMERATION", IDENTIFIER=f"DT-{_slug(enum)}", LONG_NAME=enum, **common)
        sv = _sub(d, "SPECIFIED-VALUES")
        for i, v in enumerate(values):
            ev = _sub(sv, "ENUM-VALUE", IDENTIFIER=f"EV-{_slug(enum)}-{_slug(v)}", LONG_NAME=v, **common)
            _sub(_sub(ev, "PROPERTIES"), "EMBEDDED-VALUE", KEY=str(i), OTHER_CONTENT="")

    # spec types
    types = _sub(content, "SPEC-TYPES")
    for tname, attrs in OBJECT_TYPES.items():
        t = _sub(types, "SPEC-OBJECT-TYPE", IDENTIFIER=f"SOT-{_slug(tname)}", LONG_NAME=tname, **common)
        sa = _sub(t, "SPEC-ATTRIBUTES")
        for a in attrs:
            kind = _kind(a)
            extra = {"MULTI_VALUED": "false"} if kind == "ENUMERATION" else {}
            ad = _sub(sa, f"ATTRIBUTE-DEFINITION-{kind}", IDENTIFIER=f"AD-{_slug(tname)}-{_slug(a)}",
                      LONG_NAME=a, **extra, **common)
            dt = f"DT-{_slug(a)}" if kind == "ENUMERATION" else f"DT-{kind}"
            _ref(ad, "TYPE", f"DATATYPE-DEFINITION-{kind}-REF", dt)
    _sub(types, "SPECIFICATION-TYPE", IDENTIFIER="ST-MODULE", LONG_NAME="Module", **common)
    for rel in RELATIONS:
        _sub(types, "SPEC-RELATION-TYPE", IDENTIFIER=f"SRT-{rel}", LONG_NAME=rel, **common)

    objs = _sub(content, "SPEC-OBJECTS")

    def obj(oid: str, tname: str, values: dict):
        so = _sub(objs, "SPEC-OBJECT", IDENTIFIER=f"SO-{oid}", **common)
        vals = _sub(so, "VALUES")
        for a in OBJECT_TYPES[tname]:
            v = values.get(a)
            if v is None or v == "" or v == []:
                continue
            kind = _kind(a)
            adr = f"AD-{_slug(tname)}-{_slug(a)}"
            if kind == "STRING":
                av = _sub(vals, "ATTRIBUTE-VALUE-STRING", THE_VALUE=str(v))
                _ref(av, "DEFINITION", "ATTRIBUTE-DEFINITION-STRING-REF", adr)
            elif kind == "BOOLEAN":
                av = _sub(vals, "ATTRIBUTE-VALUE-BOOLEAN", THE_VALUE="true" if v else "false")
                _ref(av, "DEFINITION", "ATTRIBUTE-DEFINITION-BOOLEAN-REF", adr)
            elif kind == "XHTML":
                av = _sub(vals, "ATTRIBUTE-VALUE-XHTML")
                _ref(av, "DEFINITION", "ATTRIBUTE-DEFINITION-XHTML-REF", adr)
                div = ET.SubElement(_sub(av, "THE-VALUE"), f"{{{XHTML}}}div")
                div.text = str(v)
            else:
                av = _sub(vals, "ATTRIBUTE-VALUE-ENUMERATION")
                _ref(av, "DEFINITION", "ATTRIBUTE-DEFINITION-ENUMERATION-REF", adr)
                _ref(av, "VALUES", "ENUM-VALUE-REF", f"EV-{_slug(a)}-{_slug(str(v))}")
        _ref(so, "TYPE", "SPEC-OBJECT-TYPE-REF", f"SOT-{_slug(tname)}")

    for r in m.requirements.values():
        obj(r.id, "Requirement", {
            "ReqIF.ForeignID": r.id, "ReqIF.Text": r.text, "Type": r.get("type"), "Status": r.get("status"),
            "Safety related": bool(r.get("safety", False)), "Verification method": r.get("verification"),
            "Allocation": r.get("allocation"), "EHSR": ", ".join(r.get("ehsr", [])),
            "Legal basis": ", ".join(r.get("legal", [])), "Baseline": r.get("baseline"),
            "Change request": r.get("cr"), "Rationale": r.get("rationale")})
    steps = ENUMS["Measure step"]
    for hid, h in m.hazards.items():
        b, a = h["before"], h["after"]
        obj(hid, "Hazard", {
            "ReqIF.ForeignID": hid, "ReqIF.Name": h["title"], "ReqIF.Text": h["situation"],
            "Lifecycle phases": ", ".join(h["phases"]), "Harm": h["harm"],
            "Risk before": f"S{b['S']} Fr{b['Fr']} Pr{b['Pr']} Av{b['Av']} C{risk_class(b)}",
            "Risk level before": risk_level(b, m.method),
            "Risk after": f"S{a['S']} Fr{a['Fr']} Pr{a['Pr']} Av{a['Av']} C{risk_class(a)}",
            "Risk level after": risk_level(a, m.method), "Justification": h.get("justification")})
        for mea in h.get("measures", []):
            obj(mea["id"], "Measure", {"ReqIF.ForeignID": mea["id"], "ReqIF.Text": mea["text"],
                                       "Measure step": steps[mea["step"] - 1]})
    for sid, s in m.safety_functions.items():
        g = s["risk_graph"]
        obj(sid, "Safety function", {
            "ReqIF.ForeignID": sid, "ReqIF.Name": s["name"],
            "ReqIF.Text": f"{s['trigger']} Reaction: {s['reaction']} Safe state: {s['safe_state']}",
            "PLr": s["plr"], "Risk graph": f"S{g['S']} F{g['F']} P{g['P']}", "Category": str(s["category"])})
    for vid, c in m.verification.items():
        obj(vid, "Verification case", {
            "ReqIF.ForeignID": vid, "ReqIF.Name": c["title"], "ReqIF.Text": c["acceptance"],
            "Verification method": c["method"], "Verification status": c["status"]})

    # relations
    rels = _sub(content, "SPEC-RELATIONS")

    def rel(kind: str, src: str, tgt: str):
        sr = _sub(rels, "SPEC-RELATION", IDENTIFIER=f"SR-{kind}-{src}-{tgt}", **common)
        _ref(sr, "SOURCE", "SPEC-OBJECT-REF", f"SO-{src}")
        _ref(sr, "TARGET", "SPEC-OBJECT-REF", f"SO-{tgt}")
        _ref(sr, "TYPE", "SPEC-RELATION-TYPE-REF", f"SRT-{kind}")

    for r in m.requirements.values():
        for kind, targets in r.links.items():
            for t in targets:
                rel(kind, r.id, t)
    for mid, mea in m.measures.items():
        rel("mitigates", mid, mea["hazard"])
        for t in mea["implemented_by"]:
            rel("implements", t, mid)
    for sid, s in m.safety_functions.items():
        for t in s["requirements"]:
            rel("realises", t, sid)
    for vid, c in m.verification.items():
        for t in c["verifies"]:
            rel("verifies", vid, t)

    # specifications (documents)
    specs = _sub(content, "SPECIFICATIONS")

    def spec(sid: str, name: str, tree: list[tuple[str, list[str]]]):
        sp = _sub(specs, "SPECIFICATION", IDENTIFIER=f"SP-{sid}", LONG_NAME=name, **common)
        _ref(sp, "TYPE", "SPECIFICATION-TYPE-REF", "ST-MODULE")
        children = _sub(sp, "CHILDREN")
        for oid, kids in tree:
            sh = _sub(children, "SPEC-HIERARCHY", IDENTIFIER=f"SH-{oid}", **common)
            if kids:
                kc = _sub(sh, "CHILDREN")
                for k in kids:
                    kh = _sub(kc, "SPEC-HIERARCHY", IDENTIFIER=f"SH-{k}", **common)
                    _ref(kh, "OBJECT", "SPEC-OBJECT-REF", f"SO-{k}")
            _ref(sh, "OBJECT", "SPEC-OBJECT-REF", f"SO-{oid}")

    for mod in MODULES:
        spec(mod, m.modules[mod]["title"], [(r.id, []) for r in m.requirements.values() if r.module == mod])
    spec("RA", "Risk assessment", [(hid, [x["id"] for x in h.get("measures", [])]) for hid, h in m.hazards.items()])
    spec("SF", "Safety functions", [(sid, []) for sid in m.safety_functions])
    spec("VER", "Verification plan", [(vid, []) for vid in m.verification])

    ET.indent(root, space=" ")
    return ET.ElementTree(root)


def write(m: Model, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    build(m).write(path, encoding="UTF-8", xml_declaration=True)
    with path.open("a", encoding="utf-8") as f:
        f.write("\n")
    return path
