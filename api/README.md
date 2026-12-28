# API contracts

One OpenAPI file for each service. Paths start with `/api/v1`. The mobile app is built against these files, so a breaking change needs a new path version.

| File | Covers | Status |
|---|---|---|
| [identity-service.yaml](identity-service.yaml) | Registration, reading and changing the profile | Slice 1; differs from today's code |
| [field-service.yaml](field-service.yaml) | Fields, soil records | Slice 1; not built |
| [ai-crop-service.yaml](ai-crop-service.yaml) | Recommendations | Slice 1; not built |
| [cultivation-service.yaml](cultivation-service.yaml) | Crop history, planting plans, area totals | Slice 1; not built |

Today's identity-service also has `/auth/login`, `/auth/refresh` and `/auth/admin-only`, and registration needs an email and password. #31 removes those endpoints and requirements.

The app reaches every service through one address, `http://localhost:8000/api/v1` in development.

All services return errors in the same shape: `status`, `message`, `errors` and `timestamp`.
