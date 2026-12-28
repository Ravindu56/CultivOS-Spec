# Slice 1: from phone number to crop recommendation

A farmer registers with a phone number, draws a field and sees which crops suit it. The client is the Flutter app, used online. Contracts: [identity](../api/identity-service.yaml), [field](../api/field-service.yaml), [ai-crop](../api/ai-crop-service.yaml).

## Flow

1. **Choose a language:** Sinhala, Tamil or English.
2. **Register:** full name and phone number. Email is optional. There is no password.
3. **Sign in:** the identity provider sends a one-time code by SMS. The first successful sign-in proves the farmer controls the number.
4. **Add a field:** enter a name, draw the boundary on a map, then choose the climatic zone and water source. The app shows the area in acres and perches.
5. **Add soil values:** optional. The farmer can skip this step.
6. **Get recommendations:** choose Maha or Yala. The app shows ranked crops with reasons and says if soil data is missing.

## Rules

### Sign-in

- The app uses the OIDC authorisation code flow with PKCE in the system browser. It never handles the code itself.
- In development a mock SMS provider shows the code. No real message is sent.
- Codes have 6 digits, expire after 5 minutes and work once. Allow 5 attempts per code and 3 codes per phone number in 15 minutes. #32 may adjust these values.
- WSO2 documents SMS codes as a first sign-in step, but this is not confirmed for version 7.1.0. #32 must prove it before the app is built. The fallback is phone and password.

### Field boundary

- A boundary is one closed GeoJSON polygon with 3 to 200 corners, in longitude and latitude order. Holes are not supported.
- Reject lines that cross, positions outside Sri Lanka, and areas under 25 square metres (about 1 perch) or over 100 hectares.
- The server calculates the area. The client's figure is only a preview.
- Overlap with another farmer's field is allowed and not reported, because boundaries are approximate.
- The farmer can move corners before saving and can use the phone's position as a corner.

### Climatic zone

The farmer chooses wet, intermediate or dry. No confirmed digital zone map was found, so the system does not work it out from the position yet.

### Soil values

- Every value is optional, but a soil record needs at least one: pH, nitrogen, phosphorus or potassium.
- pH must be from 3 to 10. Nutrients are in mg/kg and cannot be negative.
- The newest record by test date is used.

### Recommendations

The crops are paddy, maize, green gram, cowpea, groundnut, chilli, big onion and tomato.

1. Remove a crop if its rules exclude the zone, season or water source.
2. Rate the rest as high, medium or low suitability.
3. Lower the rating when pH is outside the crop's range.
4. Without a pH value, no crop rates above medium, and the result says soil data is missing.
5. Nitrogen, phosphorus and potassium add advice only. They do not change the rating.

Crops with the same rating are listed in a fixed order and share a rank. If nothing suits, return an empty list and say so.

Each rule names its Department of Agriculture source. A crop without sourced rules is left out. The rules do not consider elevation, market price or neighbouring fields, and the app says the result is general guidance.

## Acceptance tests

| ID | Test |
|---|---|
| S1-1 | A farmer registers without an email and signs in with a one-time code |
| S1-2 | Registering the same phone number twice returns 409 and creates one user |
| S1-3 | An expired, used or wrong code does not sign the farmer in |
| S1-4 | Saving a valid boundary returns its area, within 1% of a known test field |
| S1-5 | A crossing boundary, or one outside Sri Lanka, is rejected with a clear message |
| S1-6 | Sending the same new field twice creates one field |
| S1-7 | A farmer gets 404 for another farmer's field, soil records and recommendations |
| S1-8 | Without soil values, the result has no high ratings and says soil data is missing |
| S1-9 | The same inputs and rule version give the same result |
| S1-10 | Every recommended crop has at least one reason in the farmer's language |
| S1-11 | Every rule in use names its source |
| S1-12 | All screens work in Sinhala, Tamil and English |

Use invented people and fields only.

## Not included

Offline use, officers, cultivation plans, push notifications, identity verification, selling and trained models.
