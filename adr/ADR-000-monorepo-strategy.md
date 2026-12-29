# ADR-000: Monorepo Strategy for CultivOS

- **Status:** Accepted; service count amended by [ADR-006](ADR-006-five-deployable-services.md), documentation location by [ADR-007](ADR-007-separate-spec-repository.md), mobile app location by [ADR-011](ADR-011-separate-mobile-repository.md), web portal dropped by [ADR-021](ADR-021-one-app-for-every-user.md)
- **Date:** 2026-08-11

## Context

CultivOS comprises 12 microservices, a Flutter mobile app, a React web portal, and shared infrastructure. We must choose between polyrepo (one repo per service) and a monorepo.

## Decision

Use a single monorepo: `Ravindu56/CultivOS`. Path-filtered GitHub Actions (dorny/paths-filter + dynamic matrix) ensure only changed services build, test, and publish images.

## Consequences

**Positive**
- Atomic cross-service changes in one PR
- One issue tracker, one Project board, one milestone set
- Shared CI workflow templates and issue/PR templates
- Simplified onboarding: one clone, one `docker compose up`

**Negative / Mitigations**
- CI cost risk without filtering → mitigated by affected-only execution
- Repo-wide access → add CODEOWNERS as the team grows

> Renumbered from ADR-0001 on 2026-12-28, because that number collided with ADR-001 (WSO2 Identity Server).
