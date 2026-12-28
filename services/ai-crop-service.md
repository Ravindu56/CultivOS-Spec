# ai-crop-service

Port 8083. Python and FastAPI. Dependency files exist, but no code.

| ID | Requirement | Phase |
|---|---|---|
| AIC-1 | Recommend ranked crops from soil, season (Maha or Yala), region and weather | 1 |
| AIC-2 | Return the model version, a confidence value and the main reasons | 1 |
| AIC-3 | Say when inputs are missing or outside the training range, instead of guessing | 1 |
| AIC-4 | Publish `crop.recommended` | 1 |
| AIC-5 | Record the model version, dataset and evaluation results | 1 |
| AIC-6 | Account for nearby fields planning the same crop | 2 |
| AIC-7 | Detect disease, predict yield and forecast prices | 3 |

## Model approach

Start with a simple baseline and a Random Forest, served inside FastAPI. The plan quotes accuracy up to 98.2%. Do not use that figure as a target: check any model on Sri Lankan data split by region and season, and have an agronomist review the results.

The training data source is not confirmed. This is the largest risk in the service.
