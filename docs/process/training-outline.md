# 20-minute briefing: the Machinery Regulation for design engineers

**Audience:** mechanical, electrical and software engineers on the genset programme.
**Goal:** each engineer knows what changes on 20 January 2027 and what they must do differently in their own work. Legal detail is out of scope; the focus is the engineer's own tasks.
**Material:** this repository; the SPS-800 is the running example.

| Min | Topic | Key message | Example from the repository |
|---|---|---|---|
| 0-3 | Why now | The Directive is replaced by a Regulation on 20 Jan 2027, with no transition period. Units shipped from that date need the new declaration. | [conformity-route.md](../conformity-route.md) §1 |
| 3-7 | Risk assessment is a design input | Hazards are found per life phase, and measures follow the order design, safeguard, information. A warning sign does not fix an H risk. | HAZ-02: guard first, sign last |
| 7-11 | New for software and networks | Protection against corruption (1.1.9). Safety functions must not be reachable from the network. Software versions and interventions are logged and kept for 5 years. | HAZ-15, SAF-053, SAF-055 |
| 11-14 | Requirements you can test | One "shall" per requirement, no weak words, and a verification case for each. The model check catches the rest. | Run `make check`; break SUP-07 on purpose |
| 14-17 | Changes after release | Every change gets an impact analysis. Field updates are checked for substantial modification. | CR-001 |
| 17-19 | Bought-in engine | The engine supplier's declaration does not cover our interfaces: guarding, overspeed, fuel shut-off. | [supplier-interface.md](supplier-interface.md) |
| 19-20 | Questions; where to ask | Product safety owns the file; ask early, not at the release review. | - |

## Exercise (optional, 10 more minutes)

Customers ask for a **cellular modem** variant (CR-002, open). In pairs, answer:

1. Which hazards change? (Hint: HAZ-15.)
2. Which further EU act comes into scope?
3. Does the change touch the safety control system? What would that mean for SF-01 to SF-04?

## Check questions

1. A risk is H before measures. Can a warning label in the instructions alone bring it to M? *No: a step 1 or step 2 measure is needed (C09).*
2. After 20 January 2027, can a set be declared against the Directive because the design was frozen in 2026? *No: the date of placing on the market decides.*
3. A customer adds a remote-start path that bypasses the controller. Who is responsible for the modified set? *If the change is substantial, the customer becomes the manufacturer of the modified set (Art. 18).*
