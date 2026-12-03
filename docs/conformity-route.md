# Conformity route - SPS-800 under Regulation (EU) 2023/1230

This note covers how the SPS-800 gets its CE marking from 20 January 2027, and where each piece of evidence sits in this repository. The legal state was researched in December 2026. This is an engineering note, not legal advice.

## 1. Which law applies

- **Placed on the market from 20 January 2027:** Regulation (EU) 2023/1230 (Article 54). There is no transition period. Each set is judged by the date that set is placed on the market.
- **Placed on the market before that date:** Directive 2006/42/EC.

The Regulation applies directly; there is no national transposition. A set that leaves the factory in January 2027 therefore needs a declaration under one act or the other. The act depends on its date, and the cut-over has to be planned in the production and shipping schedule.

## 2. Classification

| Question | Answer for the SPS-800 | Basis |
|---|---|---|
| Machinery? | Yes. Assembled, engine-driven, moving parts, one application. | Art. 3(1) |
| Listed in Annex I? | No. It was checked against Part A (points 1-6) and Part B (points 1-19). | Annex I |
| Procedure | Internal production control (module A) | Art. 25(4), Annex VI |
| Notified body | Not needed | - |

Machine learning is not used. Annex I Part A points 5 and 6 (self-evolving safety behaviour) do not apply; neither does Annex III 1.2.1 on self-evolving behaviour.

## 3. Bought-in parts with their own conformity

| Part | Status | What the manufacturer of the set does |
|---|---|---|
| Engine (ENG) | Partly completed machinery (Art. 3(10), Art. 11) | Get the declaration of incorporation (Annex V Part B) and the assembly instructions (Annex XI); see [process/supplier-interface.md](process/supplier-interface.md) and SUP-01 to SUP-09. |
| Safety relay in SAFE | Logic unit ensuring safety functions, Annex I Part B point 17 | Keep the supplier's EU declaration of conformity on file; check type and version at incoming inspection. |
| Alternator, switchgear | Own declarations under the electrical legislation | Integration risks are assessed here (HAZ-08, HAZ-09, HAZ-11). |

The **integration** is always the set manufacturer's job. A declaration that comes with a part does not cover the interfaces between parts: the guarding of the coupling, the second speed sensor, the shutdown of the fuel valve. Those are assessed in this repository.

## 4. Technical documentation (Annex IV Part A) mapped to this repository

| Annex IV Part A content | Where it is |
|---|---|
| General description of the machine | [model/machine.yaml](../model/machine.yaml) |
| Risk assessment and the protective measures | [generated/risk-assessment.md](generated/risk-assessment.md), [method.md](method.md) |
| Safety functions and control system | [generated/safety-functions.md](generated/safety-functions.md) |
| Applied EHSR and how each is met | [generated/ehsr-checklist.md](generated/ehsr-checklist.md) |
| Standards and technical specifications used | [model/standards.yaml](../model/standards.yaml) |
| Requirements and verification (test reports when done) | [generated/requirements.md](generated/requirements.md), [generated/traceability.md](generated/traceability.md) |
| Instructions for use | Required by SAF-078 and SYS-014; not written here |
| EU declaration of conformity | Content required by SAF-079; not written here |
| Measures for series production | Not covered: needs a real factory |
| Drawings, circuit diagrams, calculations | Not covered: needs a real design |

The file must be kept for 10 years after the last unit is placed on the market (Art. 10(3)).

## 5. The harmonised-standards gap

- **Directive list:** The list of harmonised standards under the Directive is repealed with effect from 20 January 2027 (Implementing Decision (EU) 2026/2015).
- **Regulation list:** By late November 2026, no harmonised standard had been cited under the Regulation. The Commission expected a first list before the end of 2026.
- **Consequence:** On day one, the SPS-800 may have **no presumption of conformity** (Art. 20(1)) to rely on.

How this repository handles it:

1. Every applicable EHSR is shown directly. The EHSR checklist links each item to the requirements that meet it (rule C12 enforces this). It does not point to a standard and stop there.
2. The standards in [model/standards.yaml](../model/standards.yaml) are used as the state of the art: methods, distances, PLr. They are not cited as proof by citation.
3. When a list is published, compare the cited references and editions with the ones applied. If they match, add the presumption to the declaration. If not, record the deviation and the reasoning. This also applies to ISO 8528-13: the 2026 edition is not yet an EN.
4. Watch for common specifications under Art. 20(3) where no standard is cited.

## 6. What changes against the Directive for this set

| Topic | Regulation | In this repository |
|---|---|---|
| Protection against corruption | Annex III 1.1.9 | SAF-053 to SAF-058, SAF-081, SAF-082, SUP-08; HAZ-15 |
| Logging of safety software versions and interventions | Annex III 1.2.1 | SAF-055 (kept 5 years), SAF-056 |
| Safety function independent of the networked controller | Annex III 1.2.1 | SYS-008, SAF-053 |
| Digital instructions, paper copy on request | Art. 10(7) | SYS-014 |
| Declaration of conformity content | Art. 21, Annex V Part A | SAF-079 |
| Substantial modification by the manufacturer or others | Art. 3(16), Art. 18 | CR-001 assessment, [process/substantial-modification.md](process/substantial-modification.md) |
| Partly completed machinery: assembly instructions include a link to the declaration | Art. 11, Annex XI | SUP-01, SUP-02 |

## 7. Other EU legislation on the declaration

- **EMC Directive 2014/30/EU:** applies to the set.
- **Directive 2000/14/EC (outdoor noise):** power generators of 400 kW and more are "marking only". The guaranteed sound power level goes on the set and in the declaration; there is no limit value (SAF-022 and SUP-06 feed the data).
- **Regulation (EU) 2024/2847 (Cyber Resilience Act):**
  - The networked controller and gateway are products with digital elements.
  - Reporting of actively exploited vulnerabilities and severe incidents has applied since 11 September 2026, including for products already on the market.
  - The main obligations apply from 11 December 2027.
  - See SYS-016 and [process/vulnerability-handling.md](process/vulnerability-handling.md).
- **Radio Equipment Directive 2014/53/EU, including its cybersecurity delegated act:** applies only to the cellular-modem variant (CR-002, open).
- **AI Act, as amended by Regulation (EU) 2026/1744 (in force 27 July 2026):**
  - The amendment also changes the Machinery Regulation: the Commission is to adopt delegated acts that add the AI Act's high-risk requirements to Annex III.
  - This does not apply to the SPS-800, which uses no machine learning.
  - Re-check if a machine-learning function is ever added.
- **Exhaust emissions:** the rules depend on how the set and its engine are classified (non-road mobile machinery or stationary plant). They are not assessed here.

## Not verified

- No set was built, so no test, measurement or factory production control exists.
- The classification and the module choice above are the author's reading of the Regulation. They have not been confirmed by a notified body, a market surveillance authority or a lawyer.
