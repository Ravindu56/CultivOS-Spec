# ADR-010: Payments Through a Licensed Provider

**Status:** Accepted · **Date:** 2026-12-28

## Context

The implementation plan includes a stored-value wallet and escrow. Holding customer funds may need approval from the Central Bank of Sri Lanka.

## Decision

- Buyers pay through a licensed provider. PayHere is the first candidate.
- CultivOS records orders, payment status and provider references. It never holds or moves customer money.
- The wallet and escrow are out of scope. Adding either needs legal advice and a new decision record.

## Consequences

- CultivOS cannot hold money until delivery. Disputes and refunds follow the provider's process.
- How farmers receive their money depends on what the provider supports. Confirm this before Phase 2 design.
