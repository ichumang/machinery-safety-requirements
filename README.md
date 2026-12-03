# machinery-safety-requirements

This repository works one machine through the product-safety process end to end. It starts from the limits of the machine and the hazard list. It ends with traceable, testable requirements, a conformity route under the new EU Machinery Regulation, and a ReqIF file for a requirements tool such as DOORS.

The example is the **SPS-800**: a fictional containerised diesel standby generating set, 800 kVA / 640 kWe, 400 V, 20 ft container. It has a bought-in engine (partly completed machinery), a safety control channel, and a networked controller and gateway.

## What is in it

- **Risk assessment to EN ISO 12100.**
  - Contents: 20 hazards across all life phases, with 56 protective measures in the order of the three-step method.
  - Risk before measures: 10 H, 8 M, 2 L. After measures: 0 H, 12 M (each justified against the state of the art), 8 L.
  - Read it in [risk-assessment](docs/generated/risk-assessment.md). The method is in [method](docs/method.md).
- **Safety functions.** Four safety functions, with PLr from the EN ISO 13849-1 risk graph, recomputed by the check: emergency stop, independent overspeed, start inhibit in MAINTENANCE, fire shutdown. See [safety-functions](docs/generated/safety-functions.md).
- **Requirements in four modules, DOORS style.**
  - 117 requirements: stakeholder (10), system (16), safety (82), supplier (9).
  - Each has typed attributes, typed links and EARS wording.
  - Read them in [requirements](docs/generated/requirements.md) and [traceability](docs/generated/traceability.md).
- **Annex III checklist (Regulation (EU) 2023/1230).** It covers every essential health and safety requirement: 45 applicable, 11 not applicable with a reason, 1 general. See [ehsr-checklist](docs/generated/ehsr-checklist.md).
- **Conformity route.** This covers:
  - classification and module A;
  - the technical file mapped to Annex IV;
  - the gap left by harmonised standards not yet cited under the Regulation;
  - what changes against the Directive;
  - CRA and other legislation on the declaration.

  See [conformity-route](docs/conformity-route.md).
- **Change control.** Three baselines and two change requests. CR-001 (remote start) includes an impact analysis and a documented substantial-modification decision. See [change-log](docs/generated/change-log.md).
- **ReqIF 1.2 export and CSV.** The ReqIF validates against the OMG schema and is read back by an independent parser. See [doors-reqif](docs/doors-reqif.md).
- **Process documents:**
  - [audit checklist](docs/process/audit-checklist.md)
  - [20-minute training](docs/process/training-outline.md)
  - [supplier interface for partly completed machinery](docs/process/supplier-interface.md)
  - [substantial modification](docs/process/substantial-modification.md)
  - [vulnerability handling (CRA Art. 14)](docs/process/vulnerability-handling.md)

## Start reading (10 minutes)

1. [Conformity route](docs/conformity-route.md). This is the regulatory picture on one page.
2. [Risk assessment](docs/generated/risk-assessment.md). Start with HAZ-03 (unexpected start during maintenance) and HAZ-15 (corruption of the control system).
3. [Traceability](docs/generated/traceability.md). This follows hazard → measure → requirement → test.
4. CR-001 in the [change log](docs/generated/change-log.md), with the [substantial-modification procedure](docs/process/substantial-modification.md).

## How it works

```
model/*.yaml  --python -m msr check-->  18 rules (C01-C18)  --> docs/generated/check-report.md
              --python -m msr docs--->  docs/generated/*.md  (do not edit by hand)
              --python -m msr export->  exports/sps-800.reqif, exports/csv/*.csv
```

The model in `model/` is the single source:
- machine limits, risk method and hazards with measures;
- safety functions;
- requirement modules;
- verification cases;
- the Annex III list;
- the standards list;
- baselines and change requests.

The rules check what a reviewer would otherwise check by hand:
- every measure is implemented and every requirement verified;
- no H risk is left after measures, and none is reduced by information alone;
- the PLr is recomputed from the risk graph;
- every applicable EHSR is addressed, and every "not applicable" has a reason;
- one "shall" per requirement, with no weak words;
- changed objects are listed in their change request.

```
pip install -r requirements.txt
make all      # check, regenerate docs and exports, run the tests
```

On every push, CI runs the same steps and fails if the generated files differ from the committed ones.

## What is verified and what is not

**Verified by the code in this repository:**
- the model is consistent under rules C01 to C18 (0 errors, 0 warnings);
- every rule fires on a deliberately broken copy of the model;
- the PLr table matches the EN ISO 13849-1 risk graph;
- the ReqIF validates against the OMG schema, and it parses back with 232 objects and 282 relations;
- the generated documents match the model.

**Not verified:**
- **No machine was built.** All 35 verification cases are "planned", and no test was run.
- **The risk scores are one engineer's judgement.** They have not been reviewed by a team with field data.
- **No design to EN ISO 13849-1/-2.** There is no category, MTTFD, DCavg or validation, because those need a real circuit.
- **Import into DOORS or another commercial tool has not been tested** (no licence).
- **The classification and conformity route** are the author's reading of Regulation (EU) 2023/1230, researched in December 2026. They are not legal advice and have not been confirmed by an authority or a notified body.
- **Standards are referenced by number and clause, not reproduced.** The status of harmonised standards changes; see [conformity-route](docs/conformity-route.md) §5.

## Kurzfassung (Deutsch)

Dieses Repository zeigt den Produktsicherheitsprozess an einem fiktiven Stromerzeugungsaggregat im Container (SPS-800).

Es enthält:
- Risikobeurteilung nach EN ISO 12100 (20 Gefährdungen, 56 Schutzmaßnahmen);
- Sicherheitsfunktionen mit PLr nach EN ISO 13849-1;
- 117 Anforderungen in vier Modulen mit Verlinkung und Verifikation;
- Checkliste der grundlegenden Sicherheits- und Gesundheitsschutzanforderungen nach Anhang III der Maschinenverordnung (EU) 2023/1230;
- Konformitätsweg ab 20.01.2027;
- Änderungsmanagement mit Bewertung der wesentlichen Veränderung;
- ReqIF-Export für Anforderungswerkzeuge wie DOORS;
- Prozessdokumente: Auditcheckliste, Schulung, Lieferantenschnittstelle, Schwachstellenmanagement nach CRA.

Alle Verifikationen sind geplant, nicht durchgeführt. Es wurde keine Maschine gebaut. Der DOORS-Import ist nicht getestet.

---

The SPS-800 is a fictional product; nothing here describes a real machine or a real company's product. This is not legal advice. Developed with AI coding assistance. MIT licence.
