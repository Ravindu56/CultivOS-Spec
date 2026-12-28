# Slice 2 technical design

How to build [Slice 2](../product/slice-2.md). The [Slice 1 design](slice-1-design.md) still applies: timeouts, error format, outbox, logs and tracing. Limits here are starting values and have not been load-tested.

## Overview

```mermaid
flowchart LR
  Portal[Web portal] --> Edge[Edge proxy :8000]
  App[Flutter app] --> Edge
  Edge --> Identity[identity-service]
  Edge --> Field[field-service]
  Edge --> Cult[cultivation-service]
  Field -->|officer areas| Identity
  Cult -->|officer areas| Identity
  Cult -->|area list| Field
  Identity -->|user.registered, user.changed| Kafka[(Kafka)]
  Kafka --> Cult
  Cult -->|push alert| FCM[Firebase]
  FCM --> App
```

| New path under `/api/v1` | Service |
|---|---|
| `/officers`, `/admin` | identity-service |
| `/officer-fields` | field-service |
| `/crop-estimates`, `/estimate-totals`, `/kanna-decisions`, `/notices`, `/devices` | cultivation-service |

The edge proxy also serves the portal's files under `/portal/`, so the portal and the API share one address and need no cross-origin rules. Several officers in one office share an internet address, so raise the general limit from 100 to 300 requests a minute.

## Staff access

Every officer or admin endpoint checks three things, in this order:

1. The token has the needed role; otherwise 403.
2. The token's `azp` claim is the portal's client ID; otherwise 403. Only the portal's sign-in asks for the second factor, so an SMS sign-in cannot reach officer tools.
3. The area is assigned to the officer; otherwise 404.

Areas are not in the token, because they change. field-service and cultivation-service ask identity-service with the officer's own token (`GET /officers/me`) and keep the answer for 60 seconds. If identity-service is down and there is no fresh answer, return 503. Never use an old answer.

### Making someone an officer

1. A super admin finds the user by CultivOS number or phone. The phone goes in the request body, never in the address.
2. identity-service saves the role, type and areas with a reason, and marks the user `idp_sync_needed`.
3. The sync job adds the user to the `FIELD_OFFICER` group and asks the identity provider to email a link for setting a password and authenticator. Staff therefore need an email address. The project owner confirmed on 2026-12-28 that ARPAs have one.

CultivOS never sees or stores the password. Step 3 is not part of SCIM, so it needs a small adapter for each identity provider. A mail catcher receives the emails in development.

Removing an officer removes the role and areas and ends portal sessions. An access token already issued stays valid for up to 15 minutes, but the area check stops officer work within one minute.

## Areas

Add the type `ARPA_DIVISION`, whose parent is an `AGRARIAN_AREA`. It uses the same CSV file and rules as other areas. A field may have an `arpaDivisionId`. It is optional, because existing fields have none and a farmer may not know it.

An ARPA sees fields with an assigned division, tank or scheme. A field without a division is not guessed or shown through the agrarian area.

## Crop estimates

- `PUT /crop-estimates` saves a whole table in one transaction. Each row carries the version last read. If any row is outdated, nothing is saved and the 409 names the rows.
- A row with null hectares removes the estimate, which means "not known".
- Every change is kept in `crop_estimate_change` with the officer and time.
- `GET /estimate-totals` adds up divisions when asked. cultivation-service gets the area list from field-service and keeps it for one hour.
- A sum appears only with two or more divisions, so that it is never one division's figure. This hides who has reported, not personal data: an estimate describes land, not a farmer.

## Kanna decisions

A decision moves from `DRAFT` to `SENT`. Sending does all of this in one transaction:

1. Lock the decision and check its version and the daily limit.
2. Set `SENT`, the revision number, the officer and the time.
3. Create one notice, and one recipient row for each different `owner_id` in `field_copy` with that water area.
4. Create one push delivery for each recipient's active device.

The client creates the decision ID, and a repeated send of the same version returns the first result. A correction copies the decision into a new draft with the next revision number; the sent one stays current until the correction is sent.

## Notices

The notification module stores codes and values, and produces text in the reader's language when the notice is read. The note is stored for each language the officer wrote.

### Push alerts

- [ADR-017](../adr/ADR-017-push-notices.md) chooses Firebase Cloud Messaging. The message holds a fixed text in the device's language and the notice ID, nothing else.
- The app registers its device after sign-in and when the token changes, and removes it at sign-out. A device belongs to one user; signing in as another user moves it.
- A job sends waiting deliveries. After a temporary failure it tries again after 1, 5, 30 and 120 minutes, then marks the delivery failed. If Firebase says the token is unknown, delete the device.
- Accepted by Firebase does not mean seen. Officers see only how many farmers opened the notice, when that is five or more.
- Without Firebase credentials, a mock sender records the message. CI and daily work use the mock.

### SMS

The SMS sender has the same interface and only a mock in Slice 2. When a real one exists, it is used for a kanna notice when a recipient has no active device or did not open the notice within 24 hours.

SMS needs phone numbers, so cultivation-service keeps `user_contact` from `user.registered` and the new event `user.changed`. Users who registered before Slice 2 are missing from it, and Kafka keeps events for a limited time. identity-service therefore needs a one-time command that sends `user.changed` for every active user.

One SMS in Sinhala or Tamil holds 70 characters, or 67 for each part of a longer message. Write the text to fit one message with a link to the app.

## New event

`user.changed` has `eventId`, `userId`, `phone`, `preferredLanguage`, `status`, `version` and `occurredAt`. The key is `userId`. identity-service writes it to its outbox when one of those values changes. It carries no name, email or role.

## Data

| Service | Table | Main columns | Constraints |
|---|---|---|---|
| identity | `officer_profile` | `user_id`, `type`, `version`, `updated_at` | Primary key `user_id` |
| identity | `officer_area` | `user_id`, `area_id`, `area_type` | Primary key user and area; index on `area_id` |
| all three | `staff_action` | `id`, `actor_id`, `action`, `target_type`, `target_id`, `reason` null, `created_at` | Never changed or deleted by the service |
| field | `field.arpa_division_id` null | | Foreign key to `area`; index |
| cultivation | `crop_estimate` | `area_id`, `season_year`, `season`, `crop`, `hectares numeric(9,1)`, `version`, `updated_by`, `updated_at` | Primary key on the first four; `hectares` 0 or more |
| cultivation | `crop_estimate_change` | The estimate's key, `old_hectares` null, `new_hectares` null, `changed_by`, `changed_at` | Never changed |
| cultivation | `kanna_decision` | `id`, `water_area_id`, `season_year`, `season`, `revision`, `status`, `meeting_date`, `first_water_date` null, `last_water_date` null, `crops text[]`, `note jsonb`, `change_reason` null, `version`, `created_by`, `sent_by` null, `sent_at` null | Unique on water area, season and revision; at most one draft for each water area and season |
| cultivation | `notice` | `id`, `type`, `subject_id`, `content jsonb`, `created_at` | Deleted after one year |
| cultivation | `notice_recipient` | `notice_id`, `user_id`, `read_at` null | Primary key on both; index on `user_id` |
| cultivation | `device` | `id`, `user_id`, `push_token`, `language`, `last_seen_at` | Unique `push_token`; deleted after 90 days unseen |
| cultivation | `delivery` | `id`, `notice_id`, `user_id`, `device_id` null, `channel`, `status`, `attempts`, `next_attempt_at` | Unique on notice, user, device and channel, treating nulls as equal |
| cultivation | `user_contact` | `user_id`, `phone`, `language`, `active`, `user_version` | Primary key `user_id` |

Push tokens and phone numbers are personal data and are never logged.

## Web portal

| Need | Choice |
|---|---|
| Base | React with TypeScript, built with Vite, in `apps/web-portal` |
| Routing and data | React Router; TanStack Query |
| API client | Types generated from the OpenAPI files |
| Sign-in | `oidc-client-ts`: authorisation code with PKCE; tokens in memory only |
| Components | React Aria Components, styled with the [design tokens](../design/README.md#colours) |
| Languages | i18next, with one file for each language |
| Map | Leaflet, with the same satellite provider as the app |
| Tests | Vitest, Playwright, and axe for accessibility |

- Reloading the page loses the token, so the portal signs in again through the identity provider's session, without asking for the password. Sessions end after 30 minutes without activity and after 10 hours in any case.
- Each workspace loads separately, so an officer's phone does not download the buyer screens.
- The edge proxy sends a content security policy that allows only this address, the identity provider and the map tiles.
- In development, Vite serves the portal and passes `/api` to port 8000.

## Tests

The [test levels](slice-1-design.md#tests) of Slice 1 apply, plus:

- A test calls every officer and admin endpoint with a farmer's token, an SMS sign-in officer token, and an officer from another area.
- Playwright runs the officer tasks with the test issuer at 360 and 1280 px.
- The totals simulation is not affected, because estimates never enter planting totals.
- The demo data gains 8 divisions, 3 officers, estimates for 5 divisions and one sent decision.

## Not proven yet

| Question | Why it matters | Check |
|---|---|---|
| Can Keycloak and WSO2 7.1.0 require a different sign-in for the portal than for the app? | S2-2 depends on it | Before building officer endpoints |
| Does WSO2 put the client ID in `azp`? | Staff access check | Same test |
| Can both send a link that sets the password and the authenticator? | Officer setup | Same test |
| Do ARPA divisions match how officers really estimate? | Estimate tables | Survey |

## Build order

1. Sign-in test on Keycloak, then WSO2
2. ARPA divisions, officer profiles and areas
3. Portal shell with staff sign-in
4. Crop estimates and their sums in the app
5. Notices and push alerts, then kanna decisions
6. Officer field view
