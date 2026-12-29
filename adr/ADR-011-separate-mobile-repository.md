# ADR-011: Separate Mobile Repository

**Status:** Accepted, amended by [ADR-021](ADR-021-one-app-for-every-user.md) · **Date:** 2026-12-28 · **Amends:** ADR-000

## Context

The Flutter app has its own toolchain, CI, signing keys and store releases. Installed versions stay in use after the server changes, so the app and services cannot be released together.

## Decision

- The Flutter app has its own repository. The working name is `CultivOS-Mobile`.
- The code monorepo keeps the backend services, infrastructure and web portal.
- The app depends only on the OpenAPI contracts in this repository, never on service code.

## Consequences

- Mobile releases and signing secrets stay separate from the backend.
- An API change must not break app versions still in use. A breaking change needs a new path version, such as `/api/v2`.
- Slice 1 spans two code repositories. Agree its API contract here before building either side.
