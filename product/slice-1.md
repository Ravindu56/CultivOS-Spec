# Slice 1: plan a season

A farmer registers with a phone number, draws a field, sees which crops suit it and what others are planting, then shares a plan. The client is the Flutter app, used online. Contracts: [identity](../api/identity-service.yaml), [field](../api/field-service.yaml), [ai-crop](../api/ai-crop-service.yaml), [cultivation](../api/cultivation-service.yaml).

## Flow

1. **Choose a language:** Sinhala, Tamil or English.
2. **Register:** full name and phone number. Email is optional. There is no password.
3. **Sign in:** the identity provider sends a one-time code by SMS. The first successful sign-in proves the farmer controls the number.
4. **Add a field:** enter a name and draw the boundary on a satellite image. Choose paddy land or highland, the climatic zone, the water source, and the area: district, agrarian service area and, if any, the tank or scheme.
5. **Add history:** choose the crops grown in recent seasons. The farmer can skip this step.
6. **Add soil values:** optional.
7. **Compare crops:** choose the season. The app shows suitable crops with reasons, beside what others plan to plant in the same area.
8. **Share a plan:** choose a crop and how much of the field it will use. The farmer can change or withdraw it.

## Rules

### Sign-in

- The app uses the OIDC authorisation code flow with PKCE in the system browser. It never handles the code itself.
- In development a mock SMS provider shows the code. No real message is sent.
- Codes have 6 digits, expire after 5 minutes and work once. Allow 5 attempts per code and 3 codes per phone number in 15 minutes. #32 may adjust these values.
- WSO2 documents SMS codes as a first sign-in step, but this is not confirmed for version 7.1.0. #32 must prove it before the app is built. The fallback is phone and password.

### Profile

- The farmer can change their name, language and email. The phone number cannot be changed in the app yet; the help screen explains [what to do](../architecture/authentication.md#lost-phone-or-changed-number).
- If two phones change the profile at the same time, the second one gets a 409 and sees the latest version.

### Field boundary

- A boundary is one closed GeoJSON polygon with 3 to 200 corners, in longitude and latitude order. Holes are not supported.
- Reject lines that cross, positions outside Sri Lanka, and areas under 25 square metres or over 100 hectares.
- The server calculates the area. The client's figure is only a preview.
- Overlap with another farmer's field is allowed and not reported, because boundaries are approximate.
- The farmer can redraw or delete a field. Deleting it also removes its soil records, history, plans and recommendations.
- The farmer can move corners before saving and can use the phone's position as a corner.

### Field details

- Land is either paddy land or highland. Chena and home gardens count as highland.
- Water is rain only, a major scheme, a village tank or anicut, or an agro-well or pump. Choose the main source.
- The farmer may add the size in their own terms: acres, hectares, bushels of paddy sown or kilograms of seed sown. The app shows it back unchanged. It does not convert bushels or seed weight, because no verified conversion exists yet. All calculations use the drawn area.
- Land tenure is optional: own, permit, sharecropped (*ande*), leased or rotated, or other. It has no effect on any result.
- Areas come from a reference list. Slice 1 uses a small invented list.

### Climatic zone

The farmer chooses wet, intermediate or dry. A digital zone map exists (`C-086`), but its terms of reuse are not confirmed. [Slice 1b](slice-1b.md) suggests the zone from the place once the map may be used.

### Soil values

- Every value is optional, but a soil record needs at least one: pH, nitrogen, phosphorus or potassium.
- pH must be from 3 to 10. Nutrients are in mg/kg and cannot be negative.
- The newest record by test date is used.

### Recommendations

The crops are paddy, maize, green gram, cowpea, groundnut, chilli, big onion, tomato and sesame. Wet zone and upcountry crops follow in a later release.

1. Remove a crop if its rules exclude the land type, zone, season or water source.
2. Rate the rest as high, medium or low suitability.
3. Lower the rating when pH is outside the crop's range, or when a rotation rule advises against repeating the crop.
4. Without a pH value, no crop rates above medium, and the result says soil data is missing.
5. Without crop history, the result says rotation was not checked.
6. Nitrogen, phosphorus and potassium add advice only. They do not change the rating.

Crops with the same rating are listed in a fixed order and share a rank. If nothing suits, return an empty list and say so.

Each rule cites a `verified` claim in the knowledge repository. A crop without verified rules is left out. Slice 1 uses invented rules, and the app marks every result as test data. Verified facts now exist for all nine crops, and [Slice 1b](slice-1b.md) proposes to use them. The rules do not consider elevation, market price or pests from nearby crops, and the app says the result is general guidance.

### Planting plans and totals

- A season is Maha or Yala plus the year it starts. Maha 2026 runs into 2027.
- To choose the current season, Yala is counted from April to August and Maha from September to March. These months are an assumption. Real planting differs by crop, so [Slice 1b](slice-1b.md) adds a planting window for each crop.
- Totals cover the current season and the next one.
- A field can have several crops in one season. Together they cannot exceed its drawn area.
- If a field is redrawn smaller and its plans no longer fit, the app asks the farmer to correct them. Until then they do not count in the totals.
- A plan can be changed or withdrawn until the farmer marks it as planted, which happens in Slice 5.
- Totals show hectares for each crop in the chosen area. They are refreshed once a day and rounded to whole hectares.
- If fewer than five farmers plan a crop in an area, show "too few to show", without a figure.
- The screen says how many farmers have shared plans, so a small sample is not mistaken for the whole area. This count is also hidden below five.
- The app never shows another farmer's plan and never tells the farmer to avoid a crop.

## Acceptance tests

| ID | Test |
|---|---|
| S1-1 | A farmer registers without an email and signs in with a one-time code |
| S1-2 | Registering the same phone number twice returns 409 and creates one user |
| S1-3 | An expired, used or wrong code does not sign the farmer in |
| S1-4 | Saving a valid boundary returns its area, within 1% of a known test field |
| S1-5 | A crossing boundary, or one outside Sri Lanka, is rejected with a clear message |
| S1-6 | Sending the same new field twice creates one field |
| S1-7 | A farmer gets 404 for another farmer's field, soil records, recommendations, crop history and plans |
| S1-8 | Without soil values, the result has no high ratings and says soil data is missing |
| S1-9 | The same inputs and rule version give the same result |
| S1-10 | Every recommended crop has at least one reason in the farmer's language |
| S1-11 | Every rule in use names its source |
| S1-12 | All screens work in Sinhala, Tamil and English |
| S1-13 | Four farmers planning a crop give no figure; a fifth makes the total appear after the next refresh |
| S1-14 | Totals for a tank, agrarian area, district and country match the shared plans, after rounding |
| S1-15 | Changing or withdrawing a plan changes the next totals |
| S1-16 | Plans larger than the field are rejected |
| S1-17 | A size given in bushels is shown back unchanged and does not affect the area |
| S1-18 | With a rotation rule, repeating a crop lowers its rating and gives the reason |
| S1-19 | If the identity provider fails during registration, trying again completes one account |
| S1-20 | Deleting a field removes its plans from the next totals |
| S1-21 | Redrawing a field smaller than its plans asks the farmer to correct them |
| S1-22 | A hidden total cannot be worked out from the visible totals of the areas around it |
| S1-23 | Changing the language changes the app and new results at once, and is still set after signing in on another phone |
| S1-24 | The [demo data](demo-data.md) shows situations D1 to D8 |
| S1-25 | An app older than the minimum version asks for an update and keeps an unfinished field |

Use invented people and fields only.

## Not included

Officer estimates, kanna decisions, notifications, prices, weather, pest risk from nearby crops, harvest results, task tracking, offline use, identity verification, selling and trained models.
