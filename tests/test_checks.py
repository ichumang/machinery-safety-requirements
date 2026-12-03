"""The repository model passes every rule, and each rule fires on a deliberately broken copy."""

import pytest

from msr import checks


def test_repository_model_is_clean(model):
    findings = checks.run(model)
    assert findings == [], "\n".join(f"{f.rule} {f.object}: {f.message}" for f in findings)


def test_summary_counts(model):
    s = checks.summary(model, [])
    assert s["requirements"] == {"STK": 10, "SYS": 16, "SAF": 82, "SUP": 9}
    assert (s["hazards"], s["measures"], s["safety_functions"], s["verification_cases"]) == (20, 56, 4, 35)


# (rule, file, original text, broken text)
BROKEN = [
    ("C01", "requirements/SAF.yaml", "id: SAF-055,", "id: SAF-054,"),
    ("C02", "requirements/SAF.yaml", "links: {refines: [SYS-005, SYS-015]}", "links: {refines: [SYS-099]}"),
    ("C02", "verification.yaml", "verifies: [SAF-035, SAF-037]", "verifies: [STK-01]"),
    ("C03", "requirements/SUP.yaml", "shall be marked as rated", "shall be suitable and marked as rated"),
    ("C03", "requirements/SYS.yaml", "process for the set's digital elements with",
     "process for the set's digital elements and shall publish it with"),
    ("C04", "requirements/SUP.yaml", "SUP-07, text: \"The engine", "SUP-07, text: \"When lifted the engine"),
    ("C05", "requirements/SUP.yaml", "ehsr: [\"1.1.5\"], verification: inspection}",
     "ehsr: [\"1.1.5\"], verification: simulation}"),
    ("C06", "hazards.yaml", "before: {S: 4, Fr: 2, Pr: 4, Av: 3}", "before: {S: 4, Fr: 2, Pr: 4, Av: 2}"),
    ("C08", "hazards.yaml", "after: {S: 4, Fr: 2, Pr: 1, Av: 3}\n    justification: Lifting of ISO",
     "after: {S: 4, Fr: 2, Pr: 4, Av: 3}\n    justification: Lifting of ISO"),
    ("C09", "hazards.yaml", "{id: MEA-01, step: 1,", "{id: MEA-01, step: 3,"),
    ("C10", "hazards.yaml", "{id: MEA-02, step: 3,", "{id: MEA-02, step: 4,"),
    ("C11", "safety_functions.yaml", "plr: d\n    rationale: Complementary measure",
     "plr: c\n    rationale: Complementary measure"),
    ("C12", "ehsr.yaml", "applicable: no, justification: \"No operating position", "applicable: no, note: \"No operating position"),
    ("C13", "requirements/SYS.yaml", "    links: {satisfies: [STK-08]}", ""),
    ("C15", "requirements/SAF.yaml", "    cr: CR-001\n    history:", "    history:"),
    ("C16", "verification.yaml", "Overspeed trip test\", method: test", "Overspeed trip test\", method: test, status: done"),
    ("C17", "requirements/SUP.yaml", "annex_xi: residual risks, ", ""),
    ("C18", "hazards.yaml", "text: \"Mass, centre of gravity and lifting points marked on the container\"",
     "text: Mass, centre of gravity and lifting points marked on the container"),
]


@pytest.mark.parametrize("rule, path, old, new", BROKEN, ids=[f"{b[0]}-{i}" for i, b in enumerate(BROKEN)])
def test_rule_fires_on_broken_model(mutate, rule, path, old, new):
    assert rule in mutate(path, old, new)
