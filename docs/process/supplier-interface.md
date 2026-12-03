# Supplier interface: the engine as partly completed machinery

The diesel engine (ENG) is bought in as **partly completed machinery** (Regulation (EU) 2023/1230, Art. 3(10) and Art. 11). It cannot be safe on its own:
- guarding of the flywheel and fan drive;
- the final control system;
- shutdown of the fuel supply.

All of these come with the set. The supplier and the set manufacturer therefore split the EHSR between them. This page is the agreement on that split, and the incoming check.

## What the supplier delivers

| Item | Requirement | Checked by |
|---|---|---|
| EU declaration of incorporation (Annex V Part B), listing the EHSR applied and fulfilled | SUP-01 | Product safety, at supplier approval and per engine type/version |
| Assembly instructions (Annex XI) with the conditions for incorporation | SUP-02 | Design, before design freeze |
| Relevant technical documentation (Annex IV Part B), made available to authorities on reasoned request | SUP-01 | Contract clause |
| Design limits, interface data and markings for the set's own risk assessment | SUP-03 to SUP-09 | Design |

Content items used in this repository: declaration, conditions for incorporation, design limits, installation and connection, handling and transport, noise and vibration, data for the final machinery, residual risks. Each SUP requirement carries the item in its `annex_xi` attribute, and rule C17 checks that every SUP requirement has one. This grouping is our own, chosen for the incoming check. It is not a copy of the Annex XI list.

## Split of the EHSR

| EHSR (Annex III) | Supplier | Set manufacturer |
|---|---|---|
| 1.3.2 break-up during operation (overspeed) | Rotating parts designed for 125 % of rated speed (SUP-03); mounting point for a second speed sensor (SUP-04) | Independent overspeed device SF-02 (SAF-035 to SAF-037) |
| 1.3.7 / 1.3.8 moving parts | Lists the parts it leaves unguarded (SUP-09) | Fixed guards (SAF-004, SAF-005) |
| 1.5.5 / 1.5.6 hot surfaces, fire | Maximum surface temperatures (SUP-05), fuel supply limits (SUP-02) | Exhaust insulation, fire detection SF-04 |
| 1.5.8 / 1.5.9 noise, vibration | Sound power and vibration data (SUP-06) | Container attenuation, noise declaration (SAF-022) |
| 1.1.9 protection against corruption | ECU software version and change log (SUP-08) | Controller and gateway (SAF-053 to SAF-058) |
| 1.7.2 residual risks | Lists the residual risks the integrator must cover (SUP-09) | Covers them in the set's risk assessment |

## Incoming check (per engine type and version)

- [ ] The declaration of incorporation matches the engine type and software version actually delivered.
- [ ] It states that the engine must not be put into service until the final machinery has been declared in conformity.
- [ ] The assembly instructions are in a language we have agreed, and they contain a link to, or the content of, the declaration of incorporation.
- [ ] Every residual risk listed by the supplier (SUP-09) appears in the set's hazard register.
- [ ] Changes of engine software or mounting data are announced before delivery. Each one triggers a change request on our side.

## If something is missing

- **No declaration of incorporation, or the EHSR list is incomplete:** the engine type is not released for series production. As a temporary measure, we can assess the missing EHSR ourselves, but only with the supplier's data. That is recorded as a deviation.
- **Changed engine software without notice:** stop the release of affected sets. Raise a change request. Check HAZ-11 and HAZ-15.
