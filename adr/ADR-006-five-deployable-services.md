# ADR-006: Five Deployable Services

**Status:** Accepted, amended by [ADR-020](ADR-020-buyers-in-phase-1.md) · **Date:** 2026-12-28 · **Amends:** ADR-000

## Context

The original design had 12 microservices. After four months one of them has code, and the project has one developer. Each service needs its own build, database, deployment, monitoring and contracts. Several planned services also share data and change together, such as marketplace with payment, and field registry with GIS.

## Decision

Build five deployable services with modules inside them.

| Service | Replaces |
|---|---|
| identity-service | identity, user-profile, admin |
| field-service | field-registry, gis |
| ai-crop-service | ai-crop |
| cultivation-service | cultivation, resource, notification |
| marketplace-service | marketplace, payment |

- Reporting is deferred to Phase 3 and has no service until then.
- Each service has one database, with one schema per module.
- Modules call each other through public interfaces only.
- A module becomes a service when it needs separate scaling, a separate release pace or stronger isolation. That needs a new decision record.

## Alternatives

- **Keep 12 services:** clear boundaries, but too much operational work for one developer.
- **Modular monolith plus the AI service:** the least operational work, and the option the review recommended. It was not chosen; five services keep independent deployment and real service boundaries.

## Consequences

- Orders and payments can share a database transaction, so they need no saga.
- There are fewer pipelines, databases and network calls.
- Module boundaries need an automated test, or they will erode.
- Payment code shares a process with the marketplace. Reassess this before handling real money.
