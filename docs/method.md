# Risk assessment method

How the risk assessment in [generated/risk-assessment.md](generated/risk-assessment.md) was made. The scales and thresholds are kept in [model/risk_method.yaml](../model/risk_method.yaml), and the checks read them from that file. If you change the method, the checks follow the change.

## Process (EN ISO 12100:2010, clauses 5 and 6)

1. **Limits of the machine.** Intended use, reasonably foreseeable misuse, persons, life phases, space and time limits, interfaces. See [model/machine.yaml](../model/machine.yaml).
2. **Hazard identification.** Done per life phase (transport, installation, commissioning, operation, maintenance, decommissioning) and per assembly. The groups follow Annex B of EN ISO 12100 (mechanical, electrical, thermal, noise, vibration, materials and substances, ergonomic, environment). Protection against corruption and cybersecurity are added because Annex III 1.1.9 and 1.2.1 of Regulation (EU) 2023/1230 ask for them.
3. **Risk estimation.** Each hazard is estimated twice, before and after measures. One hazardous situation (who, where, doing what) is estimated per entry.
4. **Risk evaluation.** Is the risk adequately reduced?
5. **Risk reduction.** The measures follow the order of the three-step method: 1 inherently safe design, 2 safeguarding and complementary measures, 3 information for use. Every measure points to the requirements that make it verifiable.

## Estimation

The scheme is a hybrid one in the spirit of ISO/TR 14121-2. Severity is kept separate. Probability of harm is built from three scores:

- **S, severity:** 1 slight, 2 serious and reversible, 3 serious and irreversible, 4 fatal or several persons.
- **Fr, exposure:** 1 (yearly or rare tasks) to 5 (several times a day).
- **Pr, probability of the hazardous event:** 1 (prevented by design or a safety function) to 5 (expected repeatedly).
- **Av, avoidance:** 1 likely, 3 possible, 5 impossible.

The class is **C = Fr + Pr + Av** (3 to 15). The level then depends on severity:

| S | H from C | M from C |
|---|---|---|
| 4 | 9 | 6 |
| 3 | 10 | 7 |
| 2 | 12 | 9 |
| 1 | never | 13 |

## Evaluation rules (checked automatically)

- **H after measures is not acceptable** (rule C08).
- **M after measures needs a justification** that the state of the art is reached (C08). For example, a fixed guard at the reach distances of EN ISO 13857 is the state of the art for a fan. The remaining risk comes from removing the guard, and that is addressed elsewhere.
- **H before measures cannot be reduced by information alone.** At least one step 1 or step 2 measure is required (C09).
- **Severity is normally not reduced by a guard.** The usual result of a measure is a lower Pr or Fr. In this model no measure changes S. The check rejects any S or C that is higher after measures than before (C06).

## Safety functions

Where a measure depends on the control system, it becomes a safety function in [model/safety_functions.yaml](../model/safety_functions.yaml).

The required performance level comes from the risk graph of EN ISO 13849-1:2023, Annex A:

- **S** (1 slight, 2 serious)
- **F** (1 seldom or short, 2 frequent or long)
- **P** (1 avoidance possible, 2 scarcely possible)

The check recomputes PLr from S, F and P. It fails when the stated PLr differs, or when no requirement states the PLr (C11).

The risk graph only gives the target. Design and validation to EN ISO 13849-1/-2 are **not** in this repository: category, MTTFD, DCavg, CCF and the validation plan. Those need a real circuit and real component data. Every verification case is "planned".

## Limits of the method

- The scores are engineering judgement. In a real project they come from a team: design, service, product safety and the engine supplier. Field data, accident data and the C-standard (ISO 8528-13) should challenge the scores. One person working alone cannot replace that.
- Adding scores makes the scheme easy to apply and to review. However, it can hide a high value in one parameter. For that reason, severity is not added to the sum, and every H or M after measures is read again by hand.
- The scheme is the manufacturer's choice. EN ISO 12100 does not prescribe a scoring method; it requires that the method is documented and applied consistently.
