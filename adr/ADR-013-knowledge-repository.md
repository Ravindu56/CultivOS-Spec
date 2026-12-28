# ADR-013: Separate Knowledge Repository

**Status:** Accepted · **Date:** 2026-12-28 · **Amends:** ADR-007

## Decision

- `CultivOS-Knowledge` holds field notes, sources and farming facts, each with a confidence level. It is private.
- This repository refers to them by ID: `S-` for a source and `C-` for a claim.
- Product decisions may use any claim, stating how sure it is. Crop advice shown to farmers may use only `verified` claims.
- It never contains real people's personal data or data from the running platform.

## Consequences

- Evidence and decisions can change separately.
- Readers without access to the private repository cannot open the evidence, so specs must state the reason as well as the ID.
