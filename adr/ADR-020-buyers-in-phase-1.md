# ADR-020: Buyers Join in Phase 1

**Status:** Proposed · **Date:** 2026-12-29 · **Amends:** ADR-006, ADR-016

## Context

[ADR-006](ADR-006-five-deployable-services.md) plans marketplace-service for orders and payments, and the roadmap started it in Phase 2. [ADR-018](ADR-018-season-record.md) needs buyers' requests before planting, so a part of it has to come earlier. [ADR-016](ADR-016-staff-sign-in.md) leaves the sign-in of buyers open.

## Decision

- marketplace-service starts in Slice 3 with its market module: requests, reference data and market signs. Offers and agreed sales follow in Slice 4. The payment module stays in Phase 2.
- Buyers are set up by a super admin after a check. Nobody registers as a buyer alone in Phase 1.
- Buyers sign in to the portal with the same two steps as staff.
- cultivation-service keeps the link between a plan and a request, and works out how much of a request is covered. marketplace-service receives only that result, never a plan or a farmer's ID.
- ai-crop-service asks marketplace-service for the signs. If there is no answer, it returns the recommendation without them and says so.
- Contact details of a farmer go to a buyer only when the farmer makes an offer.

## Alternatives

- **Put requests into cultivation-service:** one service less to start, but requests, prices and later orders belong together, and the service already has three modules.
- **Wait for Phase 2:** less work now, but the recommendation would not see the market.

## Consequences

- One more service to build, run and watch in Phase 1. It has little data and few users at first.
- The staff sign-in of Slice 2 is needed before Slice 3.
- A selling farmer without an identity check becomes possible in Slice 4, but only for sales that are paid outside CultivOS.
- [ADR-010](ADR-010-licensed-payment-provider.md) is unchanged. CultivOS never holds money.
