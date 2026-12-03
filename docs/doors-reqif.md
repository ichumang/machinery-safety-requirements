# Requirements tool interchange: DOORS concepts and the ReqIF export

The model is kept as YAML so that it can be reviewed in Git and checked by a script. A project team would normally work in a requirements management tool such as IBM DOORS (Classic or Next) or another ReqIF-capable tool. This page shows how the model maps to DOORS concepts, and what the ReqIF export contains.

**Status:**
- [exports/sps-800.reqif](../exports/sps-800.reqif) validates against the OMG ReqIF schema, and an independent ReqIF parser reads it back with the expected numbers of objects and relations. Both checks are part of the tests.
- An import into DOORS or another commercial tool has **not** been tested, because no licence was available. Expect a mapping step on the first import (attribute types, enumeration values, link types). That is normal for ReqIF exchange.

## Mapping

| DOORS concept | In this repository | In the ReqIF export |
|---|---|---|
| Formal module | `model/requirements/STK.yaml`, `SYS`, `SAF`, `SUP`; plus the risk assessment, safety functions and verification plan | One SPECIFICATION each (7) |
| Object with Object Identifier | One entry with `id` (e.g. SAF-054) | SPEC-OBJECT; the ID is in `ReqIF.ForeignID` |
| Object Text | `text` | `ReqIF.Text` (XHTML) |
| Object hierarchy | Hazard with its measures as children | SPEC-HIERARCHY with children |
| Attribute definitions | Type, Status, Safety related, Verification method, Allocation, EHSR, Legal basis, Baseline, Change request | ATTRIBUTE-DEFINITIONs per object type; closed value lists are ENUMERATIONs |
| Link module / link types | `links: {satisfies, refines}`; measures `implemented_by`; safety function `requirements`; verification `verifies` | SPEC-RELATIONs of 6 types: satisfies, refines, implements, mitigates, realises, verifies |
| Baseline | `model/changes.yaml` baselines; the `baseline` attribute on every object | Header title and time stamp carry the current baseline |
| Change proposal / history | `cr` attribute and `history` (previous text with its baseline) | `Change request` attribute; earlier text is not exported |
| Suspect links | Rule C15: objects changed by a change request must appear in its impact analysis | Not exported; set in the target tool |
| DXL checks / views | `msr/checks.py` rules C01 to C18; generated views in `docs/generated/` | - |

## Link direction

Links point from the more detailed object to the less detailed one:

| From | Link | To |
|---|---|---|
| SYS | satisfies | STK |
| SAF | refines | SYS |
| Requirement | implements | Measure |
| Measure | mitigates | Hazard |
| SAF requirement | realises | Safety function |
| Verification case | verifies | Requirement |

With this direction, an impact analysis starting at a hazard (which measures, which requirements, which tests?) follows the incoming links. The coverage questions in an audit work the same way: "is every hazard mitigated?", "is every requirement verified?"

## Round trip in practice

1. Export: `make export` writes `exports/sps-800.reqif` and CSV files per module. The CSV files suit tools that only import spreadsheets.
2. Import into the target tool as a new project. Map `ReqIF.ForeignID` to the tool's identifier attribute, so the IDs used in hazard texts, test cases and the declaration stay the same.
3. After a change, export again. The identifiers are stable and derived from the model, so a tool that supports ReqIF update import can match objects by identifier. This was not tested.

## What a real tool adds

A real requirements tool adds functions that a Git repository can only approximate:
- multi-user editing with access rights;
- suspect-link handling after each change;
- discussions on single objects;
- electronic sign-off of baselines;
- change proposal workflows.

In this repository, pull requests, commit history and the check rules stand in for these.
