"""Risk estimation (model/risk_method.yaml) and the EN ISO 13849-1 risk graph."""

from __future__ import annotations

LEVEL_ORDER = {"L": 0, "M": 1, "H": 2}


def risk_class(p: dict) -> int:
    """Class C = exposure + probability of the hazardous event + avoidance (3..15)."""
    return int(p["Fr"]) + int(p["Pr"]) + int(p["Av"])


def risk_level(p: dict, method: dict) -> str:
    c = risk_class(p)
    band = method["levels"][int(p["S"])]
    if c >= band["H"]:
        return "H"
    if c >= band["M"]:
        return "M"
    return "L"


def plr(S: int, F: int, P: int) -> str:
    """Required performance level from the risk graph of EN ISO 13849-1 (Annex A).

    S1/S2 slight/serious injury, F1/F2 seldom-short/frequent-long exposure,
    P1/P2 avoidance possible/scarcely possible.
    """
    if (S, F, P) not in {(s, f, p) for s in (1, 2) for f in (1, 2) for p in (1, 2)}:
        raise ValueError(f"risk graph parameters out of range: S{S} F{F} P{P}")
    index = (S - 1) * 4 + (F - 1) * 2 + (P - 1)  # a b b c c d d e
    return "abbccdde"[index]
