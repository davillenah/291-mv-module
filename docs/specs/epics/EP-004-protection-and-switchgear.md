# EP-004 Protection and switchgear
Harness: `291-mv-module` · Priority: 2 · Status: open

## Goal
Select and set the devices that break MV faults.

## Scope
- Relay settings and coordination.
- Switchgear ratings and cells.
- Arc-flash assessment.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `mv-protection` module.
- [ ] `mv-switchgear` module.
- [ ] `mv-arc-flash` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
