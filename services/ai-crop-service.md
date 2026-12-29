# ai-crop-service

Port 8083. Python and FastAPI. The Slice 1 part is built, with invented rules.

| ID | Requirement | Phase |
|---|---|---|
| AIC-1 | Recommend ranked crops from land type, climatic zone, season, water source, soil and crop history | 1 |
| AIC-2 | Return the rule or model version and the main reasons | 1 |
| AIC-3 | Say when inputs are missing or outside the supported range, instead of guessing | 1 |
| AIC-4 | Publish `crop.recommended` | When a consumer exists |
| AIC-9 | Read the field and crop history from their services with the caller's token | 1 |
| AIC-13 | Keep zone, season, land and water together as one combination in each rule | 1, Slice 1b |
| AIC-14 | Show what must happen first, such as permission to use paddy land for another crop | 1, Slice 1b |
| AIC-15 | Show the planting window of each crop | 1, Slice 1b |
| AIC-16 | Take a crop off the list when the kanna meeting agreed on others for this paddy land, and say why | 1, Slice 2 |
| AIC-10 | Show the usual price range, the usual cost and return, and the season outlook as information | 1, Slice 3 |
| AIC-17 | Show the market signs and order crops with them inside one suitability level | 1, Slice 3 |
| AIC-18 | Give the source, date and coverage of every market figure, and still answer when market data is missing | 1, Slice 3 |
| AIC-19 | Read from a setting whether a crop is compared by season or by harvest month, and use the same logic for every crop | 1, Slice 3 |
| AIC-11 | Warn about pests and diseases linked to crops grown nearby | After verified rules exist |
| AIC-12 | Propose rule changes from harvest results; an agronomist approves them | 1, Slice 4 |
| AIC-5 | Record the source of every rule | 1 |
| AIC-8 | Use a trained model, with its dataset, evaluation and confidence recorded | 3 |
| AIC-6 | Withdrawn: replaced by planting totals, CUL-7 | None |
| AIC-7 | Detect disease, predict yield and forecast prices | 3 |

## Approach

[How it decides](../product/how-it-decides.md) describes the whole path from data to advice. [Slice 1](../product/slice-1.md#recommendations) defines the crops and rating rules, [Slice 1b](../product/slice-1b.md) the real rules, and [Slice 3](../product/slice-3.md) the market signs. The [API contract](../api/ai-crop-service.yaml) defines the result of Slice 1.

Requirements from AIC-13 on were added on 29 December 2026.

Phase 1 uses transparent rules based on published Department of Agriculture crop guidance. No local training data is confirmed. The interface must describe the result as rule-based, not as AI.

A trained model can replace the rules behind the same API once Sri Lankan data is available. It must beat the rules on data split by region and season. The plan quotes accuracy up to 98.2%; do not use that figure as a target.

An agronomist must review the advice before the pilot.
