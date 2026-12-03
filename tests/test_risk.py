import pytest

from msr.risk import plr, risk_class, risk_level

# Risk graph of EN ISO 13849-1, Annex A: S severity, F exposure, P avoidance -> PLr
RISK_GRAPH = {
    (1, 1, 1): "a", (1, 1, 2): "b", (1, 2, 1): "b", (1, 2, 2): "c",
    (2, 1, 1): "c", (2, 1, 2): "d", (2, 2, 1): "d", (2, 2, 2): "e",
}


@pytest.mark.parametrize("sfp, expected", RISK_GRAPH.items())
def test_plr_risk_graph(sfp, expected):
    assert plr(*sfp) == expected


@pytest.mark.parametrize("sfp", [(0, 1, 1), (3, 1, 1), (1, 3, 1), (1, 1, 0)])
def test_plr_rejects_out_of_range(sfp):
    with pytest.raises(ValueError):
        plr(*sfp)


def test_risk_class_is_sum_of_fr_pr_av():
    assert risk_class({"S": 3, "Fr": 2, "Pr": 4, "Av": 3}) == 9


# (S, Fr, Pr, Av) -> level, at the class thresholds of model/risk_method.yaml
@pytest.mark.parametrize("S, Fr, Pr, Av, expected", [
    (4, 3, 1, 5, "H"), (4, 2, 1, 5, "M"), (4, 2, 1, 3, "M"), (4, 1, 1, 3, "L"),    # S4: H>=9, M>=6
    (3, 4, 1, 5, "H"), (3, 3, 1, 5, "M"), (3, 1, 1, 5, "M"), (3, 2, 1, 3, "L"),    # S3: H>=10, M>=7
    (2, 5, 2, 5, "H"), (2, 5, 1, 5, "M"), (2, 3, 1, 5, "M"), (2, 2, 1, 5, "L"),    # S2: H>=12, M>=9
    (1, 5, 5, 5, "M"), (1, 5, 3, 5, "M"), (1, 5, 2, 5, "L"),                       # S1: never H, M>=13
])
def test_risk_level_thresholds(model, S, Fr, Pr, Av, expected):
    assert risk_level({"S": S, "Fr": Fr, "Pr": Pr, "Av": Av}, model.method) == expected
