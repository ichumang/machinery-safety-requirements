# Internal audit checklist: product safety file of a machine

This checklist is for an internal audit of one product's safety file, or for preparing the release of a new baseline. Each question names the evidence to ask for. The right-hand column shows where that evidence is for the SPS-800 example. An answer without evidence counts as "no".

Auditor: ____________ Product / baseline: ____________ Date: ____________

## A. Scope and classification

- [ ] **The legal act** for the units to be shipped is decided by shipping date. The 20 January 2027 cut-over is planned in the schedule. → [conformity-route.md](../conformity-route.md) §1
- [ ] **Classification** against Annex I is recorded, with the reason. → §2
- [ ] **Other EU legislation** that applies is listed: EMC, outdoor noise, CRA, radio equipment. → §7
- [ ] **Bought-in safety components and partly completed machinery** each have their declaration on file, matching the delivered type and version. → [supplier-interface.md](supplier-interface.md)

## B. Risk assessment

- [ ] **Limits of the machine** are stated: intended use, foreseeable misuse, persons, life phases. → `model/machine.yaml`
- [ ] **The method** is documented and applied the same way to every hazard. → [method.md](../method.md)
- [ ] **Every life phase is covered**, including transport, installation and decommissioning, not only operation. → risk assessment, column "Phases"
- [ ] **No risk is H after measures.** Every M after measures has a state-of-the-art justification. → check report, rule C08
- [ ] **No H risk is reduced by information alone.** → rule C09
- [ ] **Protection against corruption (1.1.9) is assessed** as a hazard, not only as an IT topic. → HAZ-15
- [ ] **The team and the date** of the last review are recorded. The assessment matches the current baseline. → `model/machine.yaml`, change log

## C. Requirements and traceability

- [ ] **Every protective measure** is implemented by at least one requirement (C10).
- [ ] **Every requirement** has a verification method and a verification case (C05).
- [ ] **No orphan requirements:** each traces to a measure, a safety function, an EHSR, a legal basis or a system requirement (C14).
- [ ] **Requirements are checkable:** one "shall", no weak words (C03).
- [ ] **Every applicable EHSR** is addressed. Each "not applicable" has a reason (C12). → [ehsr-checklist.md](../generated/ehsr-checklist.md)

## D. Safety functions

- [ ] **PLr** is derived from the risk graph, with S, F and P recorded (C11).
- [ ] **Design and validation** to EN ISO 13849-1/-2 exist: category, MTTFD, DCavg, CCF, validation report. *(Not in this repository.)*
- [ ] **The safety functions are independent of networked parts** and cannot be changed from the network. → SYS-008, SAF-053

## E. Change control

- [ ] **Every change after the baseline** has a change request with an impact analysis. The affected hazards are re-estimated. → [change-log.md](../generated/change-log.md)
- [ ] **Changed requirements keep their previous text and baseline.** → SAF-054 history
- [ ] **Changes to sets in the field** are assessed for substantial modification, with a written answer to each question. → [substantial-modification.md](substantial-modification.md), CR-001

## F. Information for use and declaration

- [ ] **Instructions:** digital form available, and a paper copy on request at purchase (Art. 10(7)). They cover the content of Annex III 1.7.4. → SYS-014, SAF-078
- [ ] **Markings and rating plate** are complete. → SAF-077
- [ ] **The EU declaration** follows Annex V Part A. It lists only the standards actually applied, and claims presumption only for references that are cited. → SAF-079, [conformity-route.md](../conformity-route.md) §5

## G. After placing on the market

- [ ] **The vulnerability contact** is published. The CRA reporting owner and deputy are named. The 24 h / 72 h deadlines are tested in a drill. → [vulnerability-handling.md](vulnerability-handling.md)
- [ ] **Field feedback** (service reports, complaints, incidents) flows back into the risk assessment.
- [ ] **Technical documentation** is archived for 10 years after the last unit (Art. 10(3)).

## Findings

| No. | Question | Finding | Severity (major / minor / observation) | Owner | Due |
|---|---|---|---|---|---|
| | | | | | |
