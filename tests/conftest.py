import shutil
from pathlib import Path

import pytest

from msr import checks
from msr.model import load

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def model():
    return load(ROOT)


@pytest.fixture
def mutate(tmp_path):
    """Copy model/ to a temporary root, apply one text replacement, return the rule IDs found."""

    def _mutate(rel_path: str, old: str, new: str) -> set[str]:
        shutil.copytree(ROOT / "model", tmp_path / "model")
        p = tmp_path / "model" / rel_path
        text = p.read_text(encoding="utf-8")
        assert text.count(old) == 1, f"fixture text not unique in {rel_path}: {old!r}"
        p.write_text(text.replace(old, new), encoding="utf-8")
        return {f.rule for f in checks.run(load(tmp_path))}

    return _mutate
