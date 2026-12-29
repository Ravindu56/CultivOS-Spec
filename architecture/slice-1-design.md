# Slice 1 technical design

How to build [Slice 1](../product/slice-1.md). See also the [data model](data-model.md), [mobile app](mobile-app.md) and [API contracts](../api/README.md). Timeouts and limits here are starting values; none has been load-tested.

## Overview

```mermaid
flowchart LR
  App[Flutter app] -->|OIDC in browser| IdP[Keycloak or WSO2 IS]
  App --> Edge[Edge proxy :8000]
  App -->|satellite tiles| Maps[Map provider]
  Edge --> Identity[identity-service :8081]
  Edge --> Field[field-service :8082]
  Edge --> AI[ai-crop-service :8083]
  Edge --> Cult[cultivation-service :8084]
  Identity -->|SCIM2| IdP
  AI -->|field| Field
  AI -->|crop history| Cult
  Cult -->|field| Field
  Field -->|field.changed, field.deleted| Kafka[(Kafka)]
  Kafka --> Cult
  Kafka --> AI
```

The edge proxy is a plain NGINX that gives the app one address. It routes by path, limits request rates and serves one public file, `/app-version.json`, for [app updates](mobile-release.md#asking-for-an-update). WSO2 API Manager can replace it in Phase 2.

| Path under `/api/v1` | Service |
|---|---|
| `/auth` | identity-service |
| `/fields`, `/areas` | field-service |
| `/recommendations` | ai-crop-service |
| `/crop-history`, `/planting-plans`, `/planting-totals` | cultivation-service |

## Registration

The local record comes first and an interrupted registration resumes. Nothing is rolled back in the identity provider. See [ADR-015](../adr/ADR-015-reliable-changes-across-services.md).

1. Validate the request. In one transaction, save the user as `PROVISIONING` with the farmer role, a new CultivOS ID and a CultivOS number.
2. Create the user in the identity provider through SCIM2, with the CultivOS ID as its external ID and custom attribute.
3. In one transaction, save the provider's user ID, set the status to `ACTIVE` and write `user.registered` to the outbox. Return 201.

| Situation | Result |
|---|---|
| Phone or email belongs to an active or suspended user | 409 |
| Phone belongs to a `PROVISIONING` user | Continue from step 2 with the same CultivOS ID and the new details |
| Provider says the user exists | Link it if its external ID matches; otherwise log an error and return 503 |
| Provider is slow or down | 503; the farmer can safely try again |
| Still `PROVISIONING` after 24 hours | A cleanup job checks the provider, then finishes or deletes the record |

Two simultaneous requests for one phone are settled by the unique constraint and a row lock.

## Changing the profile

identity-service owns the name, language and email. The identity provider keeps a copy of the language for the token.

1. Save the change locally, mark the user `idp_sync_needed` and return 200.
2. A job sends the change through SCIM2 about once a minute, then clears the mark. If the provider is down, it tries again later.

Until the next token, the `preferred_language` claim can be old. Services therefore use the `Accept-Language` header for replies, and the app always sends it. A new phone takes the language from the profile after sign-in.

## Tokens

- Access tokens last 15 minutes. Refresh tokens last 30 days, are replaced on each use and end at sign-out.
- Each service checks signature, issuer, expiry and the audience `cultivos-api`. The issuer and the key URL are separate settings, because a container may reach the provider at a different address from the phone.
- Suspending a user stops new tokens. An existing access token works until it expires, at most 15 minutes.

## Calls between services

| Setting | Value |
|---|---|
| Connection timeout | 1 second |
| Response timeout | 3 seconds |
| Retry | Once, after 200 ms, for a failed connection or 503, on GET only |
| Identity | The farmer's own token is passed on |
| Failure | 503 to the app, which keeps what the farmer typed and offers "try again" |

If crop history cannot be read, the recommendation fails. A result without rotation would look complete when it is not. There is no circuit breaker in Slice 1.

## Changing or deleting a field

cultivation-service reads a field from field-service the first time it needs it, then keeps a small copy. field-service writes `field.changed` or `field.deleted` to its outbox in the same transaction as the change.

- **Changed:** cultivation-service updates its copy, ignoring older versions. If the season's plans no longer fit, it marks them `needsReview`. They are left out of the totals until the farmer changes them.
- **Deleted:** cultivation-service deletes the field's plans and history, and ai-crop-service deletes its recommendations. The app warns the farmer first.

Saving a plan locks the field copy, so two plans saved together cannot exceed the field.

## Events

Each producer has an outbox table. A job sends unsent rows about once a second, in order, and marks them sent. Consumers record each `eventId` and skip repeats. After five failed attempts a message goes to `<topic>.dlt` and raises an error log.

If Kafka is down, requests still succeed and events wait in the outbox. This replaces the "log and continue" rule in #19.

## Crop rules

1. The knowledge repository exports its `verified` facts to one JSON file, with claim IDs and a short source title for each.
2. A pull request adds that file to ai-crop-service. The service never reads the private repository.
3. At startup the service checks the file against a schema and refuses to start if it is invalid.

```json
{
  "version": "TEST-1",
  "testData": true,
  "crops": [{
    "code": "SESAME",
    "names": {"en": "Sesame", "si": "තල", "ta": "எள்"},
    "landTypes": ["HIGHLAND"], "zones": ["DRY"], "seasons": ["YALA"],
    "waterSources": ["RAIN", "WELL_OR_PUMP"],
    "ph": {"min": 5.5, "max": 7.5},
    "rotation": {"avoidAfter": ["SESAME"], "seasons": 1},
    "nutrients": {"nitrogen": {"lowBelow": 20}},
    "claims": {"landTypes": "C-901", "zones": "C-901", "seasons": "C-901", "waterSources": "C-901", "ph": "C-902", "rotation": "C-903", "nutrients": "C-904"}
  }]
}
```

These values are invented. Claim IDs from `C-900` are reserved for tests. [Slice 1b](../product/slice-1b.md) proposes to replace the four separate lists with combinations, because the official guidance is given that way.

| Step | Effect |
|---|---|
| Land type, zone, season or water is not in the crop's list | Remove the crop |
| Start | High |
| pH outside the range | One level lower |
| Rotation rule matches crop history | One level lower |
| No pH from the farmer, or no pH range for the crop | Medium at most |
| Lowest level | Low |

- A crop needs verified land, zone, season and water facts. pH, rotation and nutrients are optional.
- Rotation looks at the seasons just before the chosen one. The season before Yala 2027 is Maha 2026. If one of them is not in the history, the result says rotation was not checked.
- A nutrient below its limit adds advice to ask the agrarian service centre. It never gives an amount of fertiliser.
- Crops with the same rating share a rank, and the next rating gets the next number: 1, 1, 2.
- Results store codes and rule version. Text is produced in the requested language when read.
- With test rules, every result has `testData: true` and the app shows a clear "test data" banner.
- The setting `ALLOW_TEST_RULES` is off by default. The service then refuses to load test rules.

## Planting totals

A job runs at 02:00 Sri Lanka time for the current and next season. It writes a new set of totals, then makes it live in one step, so readers never see a partial result. A development-only command runs it on demand.

Hiding small groups is not enough, because someone could find a hidden total by adding or subtracting the visible ones. For each crop and season, the job therefore builds the visible set step by step:

1. Count distinct farmers in each area, not fields or plans.
2. Start with every area hidden.
3. Go through the country, districts, agrarian areas, then tanks and schemes, largest first within each type. Skip any area with one to four farmers.
4. Show the area only if no combination of the visible areas then reveals a group of one to four farmers. If one does, keep the area hidden.
5. Do the same for the overall farmer count.
6. Round to whole hectares.

Step 4 must cover any number of areas, not only one area taken out of another. With 20, 10, 2 and 2 farmers in four districts, the country minus the two large districts shows the last four farmers together. The largest two districts therefore cannot both be shown beside the country.

The [simulation](checks/planting_totals.py) compares both versions, including farmers with several fields. Checking one area at a time leaked in 31 of 200 cases. Checking every combination leaked in none, and showed 72% of the areas with five or more farmers instead of 75%.

cultivation-service does this with a graph. Each pair of agrarian area and water area is an edge, and whatever the visible totals reveal is a cut of the graph. An area can be shown if every new cut has at least five different farmers. With 100,000 invented plans the job takes about three seconds.

Hiding more than necessary is acceptable. Showing too much is not. Comparing one day with the next can still hint at a single new plan, and fake accounts could defeat the limit of five. Review both before the pilot.

## Reference areas

Areas are a CSV file in field-service, loaded by a migration with fixed IDs. A changed name updates the row. A removed area is marked inactive, never deleted, so existing fields keep it. Slice 1 uses invented areas, shared with the [demo data](../product/demo-data.md).

## Environments

Everything runs on one laptop. See [ADR-014](../adr/ADR-014-laptop-environments.md).

| Environment | Identity provider | Use |
|---|---|---|
| Daily | Keycloak; test users sign in with a shared development password | Building features |
| Sign-in | WSO2 IS with the mock SMS provider | Sign-in work and release checks |
| CI | Test issuer that signs its own tokens | Automated tests |

A phone or emulator reaches the laptop with `adb reverse`, so the app and the services use the same `localhost` addresses. WSO2's own certificate is not trusted by phones; #30 must add a development certificate and explain how to install it on a test phone.

## Security

- The edge proxy allows 5 registrations an hour and 100 other requests a minute from one address. These limits return 429.
- Request bodies are limited to 256 KB.
- Registration reveals whether a number is registered. The rate limit reduces this; review it before the pilot.
- Logs contain CultivOS IDs only: no phone numbers, names, coordinates, tokens or codes.

## Logs and tracing

Services write JSON logs with a trace ID, passed on through HTTP and Kafka headers. The error response carries the trace ID in the `X-Trace-Id` header. Each service has a health endpoint that checks its database. Measure request rate, errors, duration, outbox age and the age of the latest totals.

## Tests

| Level | Covers |
|---|---|
| Unit | Rule ratings, hiding of totals, CultivOS numbers, area limits |
| Service | Real PostgreSQL and Kafka in Testcontainers, with other services faked |
| Contract | Every response checked against the OpenAPI file; clients generated from the same file |
| Token | Keycloak and WSO2 tokens carry the same claims |
| End to end | One automated test for each of S1-1 to S1-22, named by ID |

CI runs everything except the WSO2 tests, which run by hand before a release.

## Build order

1. Development stack: Keycloak, edge proxy, test issuer (#30)
2. SMS sign-in proof on WSO2 (#32)
3. field-service, then identity-service (#31)
4. cultivation-service, then ai-crop-service with test rules
5. Flutter app, screen by screen, starting once field-service works
