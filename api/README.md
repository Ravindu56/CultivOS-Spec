# API contracts

One OpenAPI file for each service. Paths start with `/api/v1`. The mobile app is built against these files, so a breaking change needs a new path version.

| File | Covers | Status |
|---|---|---|
| [identity-service.yaml](identity-service.yaml) | Registration, reading and changing the profile; officers from Slice 2 | Slices 1 and 2; differs from today's code |
| [field-service.yaml](field-service.yaml) | Fields, soil records; officer view from Slice 2 | Slice 1 built; Slice 2 not built |
| [ai-crop-service.yaml](ai-crop-service.yaml) | Recommendations | Slice 1 built, with test rules |
| [cultivation-service.yaml](cultivation-service.yaml) | Crop history, planting plans, area totals; estimates, kanna decisions and notices from Slice 2 | Slice 1 built; Slice 2 not built |

Today's identity-service also has `/auth/login`, `/auth/refresh` and `/auth/admin-only`, and registration needs an email and password. #31 removes those endpoints and requirements.

The app reaches every service through one address, `http://localhost:8000/api/v1` in development.

All services return errors in the same shape: `status`, `message`, `errors` and `timestamp`.

Operations tagged `Slice 2` are not needed for Slice 1. They change nothing that Slice 1 uses.

Slices 1b and 3 have no contract yet, and the Slice 2 operations do not hold the [additions of 29 December 2026](../product/slice-2.md#additions-2026-12-29). marketplace-service gets its file with the Slice 3 design.
