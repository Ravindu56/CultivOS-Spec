# ai-crop-service

Port 8083. Python and FastAPI. Dependency files exist, but no code.

| ID | Requirement | Phase |
|---|---|---|
| AIC-1 | Recommend ranked crops from soil, season (Maha or Yala), region and weather | 1 |
| AIC-2 | Return the rule or model version and the main reasons | 1 |
| AIC-3 | Say when inputs are missing or outside the supported range, instead of guessing | 1 |
| AIC-4 | Publish `crop.recommended` | 1 |
| AIC-5 | Record the source of every rule | 1 |
| AIC-8 | Use a trained model, with its dataset, evaluation and confidence recorded | 3 |
| AIC-6 | Account for nearby fields planning the same crop | 2 |
| AIC-7 | Detect disease, predict yield and forecast prices | 3 |

## Approach

Phase 1 uses transparent rules based on published Department of Agriculture crop guidance. No local training data is confirmed. The interface must describe the result as rule-based, not as AI.

A trained model can replace the rules behind the same API once Sri Lankan data is available. It must beat the rules on data split by region and season. The plan quotes accuracy up to 98.2%; do not use that figure as a target.

An agronomist must review the advice before the pilot.
