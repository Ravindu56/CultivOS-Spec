# ADR-009: User Identifiers

**Status:** Accepted · **Date:** 2026-12-28

## Context

Farmers may have no email. The identity provider issues its own user ID, which would change if the provider changed. Documents and phone support need a number that people can read, and officers need to verify a person's identity.

## Decision

| Identifier | Purpose | Visible to |
|---|---|---|
| CultivOS user ID (UUID) | References in every service, event and token | Systems only |
| CultivOS number | Documents, SMS and support calls | The user and staff |
| National identity number (NIC) | Verifying a person | The user and the verifying officer |
| Identity provider ID (`sub`) | Linking a local profile to its sign-in account | identity-service only |

- identity-service creates the UUID before it creates the sign-in account. The token carries it as the `cultivos_id` claim.
- The CultivOS number has the form `CVO-2026-0004820`: a prefix, the registration year, a six-digit sequence and a Luhn check digit calculated over those six digits. It is unique and never changes or gets reused.
- The CultivOS number is a reference, not a secret. It must never sign a user in or grant access.
- The NIC is optional until verification. It is encrypted, with a separate keyed hash to detect duplicates. It never appears in tokens, events, logs or documents.
- Phone is required and unique. Email is optional and unique when present.

## Consequences

- Changing the identity provider does not break references between services.
- The identity provider needs a custom attribute mapped to `cultivos_id`; #30 must configure it.
- The six-digit sequence allows 999,999 registrations a year. A national rollout needs a longer one.
- Encryption and hash keys must be kept outside the database.
