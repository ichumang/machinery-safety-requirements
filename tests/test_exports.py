"""ReqIF and CSV exports: schema-valid, readable by an independent parser, complete and deterministic."""

import csv
from pathlib import Path

import pytest
import reqif
import xmlschema
from reqif.parser import ReqIFParser

from msr import csv_export, reqif_export

XSD = Path(reqif.__file__).parent / "reqif_schema" / "reqif.xsd"


@pytest.fixture(scope="module")
def reqif_file(model, tmp_path_factory):
    return reqif_export.write(model, tmp_path_factory.mktemp("reqif") / "sps-800.reqif")


def expected_relations(m):
    n = sum(len(r.links.get("satisfies", [])) + len(r.links.get("refines", [])) for r in m.requirements.values())
    n += sum(len(x.get("implemented_by", [])) for x in m.measures.values())   # implements
    n += len(m.measures)                                                          # mitigates
    n += sum(len(s.get("requirements", [])) for s in m.safety_functions.values())  # realises
    n += sum(len(c.get("verifies", [])) for c in m.verification.values())         # verifies
    return n


def test_reqif_is_valid_against_the_omg_schema(reqif_file):
    errors = list(xmlschema.XMLSchema(XSD).iter_errors(str(reqif_file)))
    assert errors == [], errors[0] if errors else ""


def test_reqif_parses_with_independent_reader(model, reqif_file):
    content = ReqIFParser.parse(str(reqif_file)).core_content.req_if_content
    objects = (len(model.requirements) + len(model.hazards) + len(model.measures)
               + len(model.safety_functions) + len(model.verification))
    assert len(content.spec_objects) == objects
    assert len(content.spec_relations) == expected_relations(model)
    assert len(content.specifications) == 7


def test_reqif_is_deterministic(model, tmp_path):
    a = reqif_export.write(model, tmp_path / "a.reqif").read_bytes()
    b = reqif_export.write(model, tmp_path / "b.reqif").read_bytes()
    assert a == b


def test_csv_columns_and_rows(model, tmp_path):
    csv_export.write(model, tmp_path)
    for mod in ("STK", "SYS", "SAF", "SUP"):
        with (tmp_path / f"{mod}.csv").open(encoding="utf-8") as f:
            rows = list(csv.reader(f))
        assert rows[0] == csv_export.COLUMNS
        assert len(rows) - 1 == sum(1 for r in model.requirements.values() if r.module == mod)
