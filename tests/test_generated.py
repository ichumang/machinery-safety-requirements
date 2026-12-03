"""Committed outputs (docs/generated, exports) must match what the model produces now."""

from pathlib import Path

from msr import checks, csv_export, reqif_export, report

ROOT = Path(__file__).resolve().parents[1]


def _same_tree(generated: list[Path], committed_dir: Path, base: Path):
    for p in generated:
        committed = committed_dir / p.relative_to(base)
        assert committed.exists(), f"{committed} missing - run `make all`"
        assert committed.read_bytes() == p.read_bytes(), f"{committed} is out of date - run `make all`"


def test_generated_docs_up_to_date(model, tmp_path):
    paths = report.write_all(model, checks.run(model), tmp_path)
    _same_tree(paths, ROOT / "docs" / "generated", tmp_path)


def test_exports_up_to_date(model, tmp_path):
    paths = [reqif_export.write(model, tmp_path / "sps-800.reqif")] + csv_export.write(model, tmp_path / "csv")
    _same_tree(paths, ROOT / "exports", tmp_path)
