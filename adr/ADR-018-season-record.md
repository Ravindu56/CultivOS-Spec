# ADR-018: One Season Record from Plan to Sale

**Status:** Proposed · **Date:** 2026-12-29

## Context

The project owner wants CultivOS to be an operating system for the farm supply chain. The first specs describe good advice for one farmer, and a marketplace that comes a phase later and is not joined to it.

Buyers' needs do not reach most farmers before they plant (`C-203`, `C-209`), and most vegetables arrive at the economic centres without an order (`C-211`). Services for growing advice and for selling a harvest exist already. We did not find one that joins farmers' plans, the kanna decision and buyers' needs before planting.

## Decision

- CultivOS is built around two shared objects:
  - The **season record:** one field, one crop, one season. It moves from planned to planted, harvested and sold. It can also end as withdrawn or lost.
  - The **buyer request:** one buyer, one crop, one season, an amount and districts.
- Every feature must create, move or read one of the two. A feature that does neither is left out or needs a new record.
- The first complete chain ends at the agreed sale. Payment, transport, storage, credit and inputs stay outside Phase 1.
- State registers and market apps are neighbours. CultivOS reads public figures and may pass totals on. It does not copy their registers.
- cultivation-service owns the season record and marketplace-service owns the requests. The planting plan of Slice 1 is the first state of the season record, so nothing that is built has to change.

## Alternatives

- **Advice app:** smallest, but several exist, and advice alone does not reach the buyer.
- **Marketplace first:** easy to explain, but it starts after the harvest, when the farmer has no choice left. Earlier ones had trouble: large growers and buyers in one study were content with the way they trade (`C-233`).
- **Everything, with transport, storage and credit:** the full chain, but far too much for one developer, and it needs partners who do not exist yet.

## Consequences

- The marketplace moves forward in part ([ADR-020](ADR-020-buyers-in-phase-1.md)).
- Growing tasks and disease detection lose priority.
- The value depends on two sides taking part. Without buyers, CultivOS is still useful for plans and kanna decisions.
- If the state platform for service centres (`C-122`) covers plans and kanna decisions as well, CultivOS should connect to it and not compete.
