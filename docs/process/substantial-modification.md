# Procedure: is a change a substantial modification?

**Applies to:**
- changes to sets already placed on the market (hardware retrofits, software and parameter updates), by our service or requested by a customer;
- customer questions about changes they plan to make themselves.

**Owner:** product safety. **Input:** the change request with its impact analysis ([model/changes.yaml](../../model/changes.yaml)).

## Legal test (Regulation (EU) 2023/1230, Art. 3(16) and Art. 18)

A change is substantial only if **all** of the following hold:

1. It is made by physical or digital means after the set was placed on the market or put into service.
2. It was **not foreseen or planned** by the manufacturer. This means it is not covered by the original risk assessment and instructions.
3. It **creates a new hazard or increases an existing risk**.
4. Reducing that risk **requires** one of these:
   - new guards or protective devices whose processing needs a **change of the existing safety control system**, or
   - additional protective measures for **stability or mechanical strength**.

Whoever carries out a substantial modification is treated as the manufacturer of the modified set (Art. 18). They must carry out a new conformity assessment (Art. 25) and issue a new declaration. When the modified set is part of an assembly, those obligations cover only the affected machine.

## Steps

1. **Describe the change** in the change request: what changes, on which sets (serial numbers or baseline), and by whom.
2. **Re-estimate the risk.** For every hazard the change touches, estimate the risk again with the method in [../method.md](../method.md). Record the hazards in `risk_re_estimated`.
3. **Answer questions 2 to 4 above** in writing, in `substantial_modification` of the change request. "No" answers need a reason. Example: "SF-03 already blocks every start in MAINTENANCE".
4. **Decide** (product safety signs; design lead reviews):
   - **Not substantial:** update the risk assessment, requirements and instructions; verify; release the change. The existing declaration stays valid.
   - **Substantial:** the modified sets need a new conformity assessment, technical documentation, declaration and CE marking before they return to service.
   - **Unclear:** treat as substantial, or ask the market surveillance authority or a notified body for an opinion before release.
5. **Release only with verification passed.** Every new or changed requirement has a passed verification case, and the instructions are updated.
6. **Keep the record** with the technical documentation (10 years, Art. 10(3)).

## Worked example: CR-001, remote start for monthly test runs

- **Question 3:** yes, a new way to start the engine (HAZ-03), and a new attack surface (HAZ-15).
- **Question 4:** no. The protective measure against a start during maintenance (SF-03, PL d) already exists in every BL-1.0 set and is unchanged. The new measures are authentication, rejection in OFF and MAINTENANCE, and logging. They sit in the gateway and the controller, not in the safety control channel. No stability or strength measure is needed.
- **Result:** not substantial (manufacturer's assessment). The field update is released only with VER-27 passed and the instructions updated.

The reasoning stands or falls with SF-03. Suppose a later change made the remote path able to bypass the MAINTENANCE selector, or required a change to the safety relay wiring. Then question 4 would be answered yes.

## For customers

Customers who plan a change themselves get this test and the relevant extract of the risk assessment. If the change is substantial, they become the manufacturer of the modified set. A typical example is adding a second remote-start path that bypasses the controller.
