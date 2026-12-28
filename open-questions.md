# Open questions

None of these block Slice 1.

| # | Question | Needed for | Suggested answer |
|---|---|---|---|
| 5 | Which SMS provider? | Pilot gate | Use a mock provider in development; compare providers in #32 |
| 10 | Which roles may people choose when they register themselves? | Phase 2 | Farmer and consumer freely; trader, retailer and supplier after approval |
| 11 | How do farmers receive money from the payment provider? | Phase 2 | Check PayHere's payout options first |
| 12 | Where will Sri Lankan crop training data come from? | Phase 3 models | Approach the Department of Agriculture |

## Resolved on 2026-12-28

| # | Question | Answer |
|---|---|---|
| 1 | Is email optional? | Yes. Phone is required. [ADR-009](adr/ADR-009-user-identifiers.md) |
| 2 | Which user ID do services store? | The CultivOS user ID, with a separate number for documents. [ADR-009](adr/ADR-009-user-identifiers.md) |
| 3 | What are the milestone dates? | None. Phases have exit criteria. [Roadmap](product/roadmap.md) |
| 4 | What powers the first recommendations? | Rules from published crop guidance, until local data is available. [ai-crop-service](services/ai-crop-service.md) |
| 6 | When must a farmer be verified? | Before selling. [identity-service](services/identity-service.md) |
| 7 | Is there a wallet or escrow? | No. [ADR-010](adr/ADR-010-licensed-payment-provider.md) |
| 8 | Who grants officer and manager roles? | Super admin only, for now. [Authentication](architecture/authentication.md) |
| 9 | Is CROPIX access available? | Not yet. Integration is optional in Phase 3. [Roadmap](product/roadmap.md) |

The implementation plan cites a fuller "Comprehensive Technical & Product Specification". It was not available when these documents were written and should be compared with them when found.
