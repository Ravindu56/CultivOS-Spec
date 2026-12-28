# ai-crop-service

Port 8083. Python and FastAPI. Dependency files exist, but no code.

| ID | Requirement | Phase |
|---|---|---|
| AIC-1 | Recommend ranked crops from land type, climatic zone, season, water source, soil and crop history | 1 |
| AIC-2 | Return the rule or model version and the main reasons | 1 |
| AIC-3 | Say when inputs are missing or outside the supported range, instead of guessing | 1 |
| AIC-4 | Publish `crop.recommended` | When a consumer exists |
| AIC-9 | Read the field and crop history from their services with the caller's token | 1 |
| AIC-10 | Show market prices and seasonal weather risk for each crop | 1, Slice 3 |
| AIC-11 | Warn about pests and diseases linked to crops grown nearby | After verified rules exist |
| AIC-12 | Propose rule changes from harvest results; an agronomist approves them | 1, Slice 4 |
| AIC-5 | Record the source of every rule | 1 |
| AIC-8 | Use a trained model, with its dataset, evaluation and confidence recorded | 3 |
| AIC-6 | Withdrawn: replaced by planting totals, CUL-7 | None |
| AIC-7 | Detect disease, predict yield and forecast prices | 3 |

## Approach

[Slice 1](../product/slice-1.md#recommendations) defines the crops and rating rules. The [API contract](../api/ai-crop-service.yaml) defines the result.

Phase 1 uses transparent rules based on published Department of Agriculture crop guidance. No local training data is confirmed. The interface must describe the result as rule-based, not as AI.

A trained model can replace the rules behind the same API once Sri Lankan data is available. It must beat the rules on data split by region and season. The plan quotes accuracy up to 98.2%; do not use that figure as a target.

An agronomist must review the advice before the pilot.
