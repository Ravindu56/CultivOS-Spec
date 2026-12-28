# Open questions

| # | Question | Blocks | Suggested answer |
|---|---|---|---|
| 1 | Is email optional? ADR-001 says farmers have none, but registration and the `users` table require it. | #31, #32 | Make email optional and phone required |
| 2 | Do other services store the identity provider's `sub` or a CultivOS user ID? | #31 and every new service | Carry a stable CultivOS user ID as a claim, so changing provider does not break references |
| 3 | What are the real milestone dates? | Planning | Reset after the first slice works |
| 4 | Where does crop training data come from, and may it be used? | ai-crop-service | Confirm a source before writing model code |
| 5 | Which SMS provider? | #32 | Decide in the spike |
| 6 | Must a farmer be verified before adding a field? | field-service | Not for the pilot |
| 7 | Is a wallet or escrow legally possible? | Payment module | Use a licensed provider and hold no funds |
| 8 | Who can grant officer and manager roles? | #31 | Super admin only |
| 9 | Is CROPIX access available? | Phase 3 integration | Ask early; do not deploy Micro Integrator before then |

The implementation plan cites a fuller "Comprehensive Technical & Product Specification". It was not available when these documents were written and should be compared with them when found.
