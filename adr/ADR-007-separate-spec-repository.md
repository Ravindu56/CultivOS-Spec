# ADR-007: Separate Specification Repository

**Status:** Accepted · **Date:** 2026-12-28 · **Amends:** ADR-000

## Context

Specifications were spread across the code repository, GitHub issues, Notion and a local plan, and they disagreed.

## Decision

- `CultivOS-Spec` holds product scope, architecture, requirements, API contracts and decision records.
- `CultivOS` holds code, the developer setup guide and the contribution guide.
- GitHub issues track work and link to requirement IDs.
- Notion is for planning notes. It is not a source for technical decisions.

## Consequences

- Specifications have one versioned home.
- A code change and its specification change are now two pull requests. They must link to each other, or the two repositories will drift.
