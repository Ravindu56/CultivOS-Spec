# Roadmap

| Phase | Scope | Services |
|---|---|---|
| 1 | Registration, fields, crop recommendations, cultivation tracking, notifications | identity, field, ai-crop, cultivation |
| 2 | Marketplace, payments, maps, inputs | marketplace, plus GIS and resource modules |
| 3 | Advanced models, reporting, government integration, administration | reporting placement to be decided |

Phase 1 scope follows the Notion project home and the implementation plan. The code README listed a narrower scope, which this table replaces.

## Proposed first slice

Status: proposed.

Build one path through the system before widening any service:

1. A farmer registers and signs in with a token from the identity provider.
2. The farmer creates a field with a location and soil values.
3. The system returns a crop recommendation with its reasons.

This tests authentication, spatial data, events and the AI service together. Cultivation tracking and notifications follow.

## Schedule

The implementation plan estimates 18 months. The GitHub milestones put Phases 1 and 2 on 2026-12-31 and Phase 3 on 2027-01-31. On 2026-12-28 only identity-service has code, so those dates need to be reset. See [open questions](../open-questions.md).
