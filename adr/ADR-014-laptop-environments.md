# ADR-014: Laptop Environments and Keycloak for Daily Work

**Status:** Accepted · **Date:** 2026-12-28 · **Amends:** ADR-001

## Context

CultivOS runs on one developer's laptop with 14 GB of memory for now. WSO2 Identity Server is heavy for daily use. Keycloak 26.8 [supports SCIM](https://www.keycloak.org/docs/26.8.0/release_notes/), which was a preview in 26.7, but it has no built-in SMS codes.

## Decision

- Demonstrations and development run on the laptop. There is no hosted environment until one is needed.
- Keycloak 26.8.x is the daily identity provider. This replaces 26.7.x in ADR-001.
- WSO2 Identity Server stays the target. It is used for sign-in work and before each release.
- identity-service creates users through one SCIM2 client for both products. Differences are settings, such as the attribute name for the CultivOS ID.
- In Keycloak, test users sign in with a shared development password. SMS sign-in is tested only with WSO2.

## Consequences

- Daily work needs less memory, but SMS sign-in can break unnoticed between WSO2 tests.
- Automated tests must compare the token claims of both products.
- Nobody can use CultivOS when the laptop is off. A hosted environment is needed before the pilot.
