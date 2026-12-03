import pytest

from msr.checks import ears_pattern, weak_words


@pytest.mark.parametrize("text, pattern", [
    ("The controller shall log every start.", "ubiquitous"),
    ("When the emergency stop is actuated, the controller shall close the fuel valve.", "event"),
    ("While the selector is in MAINTENANCE, the controller shall inhibit every start.", "state"),
    ("If the speed signal is lost, then the controller shall stop the engine.", "unwanted"),
    ("Where a remote gateway is fitted, the gateway shall authenticate every request.", "optional"),
    ("When the door opens the controller shall stop.", "malformed"),
])
def test_ears_pattern(text, pattern):
    assert ears_pattern(text) == pattern


def test_weak_words_found():
    assert weak_words("The guard shall be suitable and easily removable.") == ["suitable", "easily"]


def test_weak_words_whole_words_only():
    # 'easy' inside 'uneasy' or a hyphenated compound is not a hit
    assert weak_words("The uneasy-looking label shall be fixed.") == []
