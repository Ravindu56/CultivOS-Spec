# ADR-012: Shared Planting Information Comes First

**Status:** Accepted, amended by [ADR-019](ADR-019-market-signs.md) · **Date:** 2026-12-28

## Context

The first design centred on which crops suit a field. The project owner's field knowledge (source `S-001`) is that farmers already judge this from experience. They have only a rough idea of what others are planting, although it affects prices, pests and supply.

## Decision

- The first slice lets farmers share planting plans and see totals for their area, beside crop suitability.
- Totals cover a tank or scheme, an agrarian service area, a district and the country.
- CultivOS shows numbers and does not tell farmers to avoid a crop. If everyone followed the same warning, they could all move to the same alternative.
- Totals based on fewer than five farmers are hidden.
- Officer estimates fill gaps from Slice 2. They are labelled and shown beside farmer plans, never added to them, because the same land could be counted twice.

## Consequences

- cultivation-service becomes part of Slice 1.
- The totals are of little use with few farmers. Until officers add estimates, demonstrations use invented data.
- The evidence is one interview. Test the idea with farmers before the pilot.
