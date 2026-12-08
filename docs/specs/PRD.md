# Product requirements

## Purpose
Medium-voltage (above 1 kV and up to 33 kV) electrical engineering harness: produce medium-voltage engineering calculation reports and data from validated project inputs, with traceable results.

## Users
A designer who owns the project data, and the licensed professional who reviews and signs.

## In scope
- Medium-voltage networks, cables and overhead lines up to 33 kV.
- Fault levels and protection of the network.
- Substations: switchgear, MV/LV transformers, protection relays.
- Arc-flash assessment at medium voltage.
- Reports in Spanish or English, rebuilt from templates on every run, and numbered simulations with fictitious data.

## Out of scope
- Low-voltage distribution (`291-lv-module`).
- Earthing grids and lightning (`291-elp-module`).
- Civil works of the substation (`291-csa-module`).
- Drawings (`291-dwg-module`).
- Approval of engineering.

## Requirements
1. A change in an earlier module propagates through the whole pipeline.
2. Templates hold no project data and are never written by code.
3. Offline runs are reproducible.
4. Nothing private is published to the repository.
5. No norm value is hard-coded: it is read from `knowledge/standards` and stays `pending review` until a person approves it.

## Epics
| ID | Epic | PRD |
|---|---|---|
| EP-001 | Foundation | `docs/specs/epics/EP-001-foundation.md` |
| EP-002 | Network and fault levels | `docs/specs/epics/EP-002-network-and-fault-levels.md` |
| EP-003 | MV cables and lines | `docs/specs/epics/EP-003-mv-cables-and-lines.md` |
| EP-004 | Protection and switchgear | `docs/specs/epics/EP-004-protection-and-switchgear.md` |
| EP-005 | Substations and transformers | `docs/specs/epics/EP-005-substations-and-transformers.md` |
| EP-006 | Deliverables | `docs/specs/epics/EP-006-deliverables.md` |
| EP-007 | Contracts and integration | `docs/specs/epics/EP-007-contracts-and-integration.md` |
