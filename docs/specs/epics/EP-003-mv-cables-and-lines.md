# EP-003 MV cables and lines
Harness: `291-mv-module` · Priority: 2 · Status: open

## Goal
Size cables and lines for current, short circuit and screen.

## Scope
- Ampacity and installation conditions.
- Thermal short-circuit withstand and screen sizing.
- Voltage drop and losses.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `mv-cable-sizing` module.
- [ ] `mv-cable-screen` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
