# ADR-017: Notices in the App with Push Alerts

**Status:** Accepted · **Date:** 2026-12-28

## Context

Farmers under a tank must hear about kanna decisions. SMS reaches every phone but costs money, and no provider is chosen. Android push alerts from a closed app need Google's service in practice.

## Decision

- The notice in the app is the record. Alerts only point to it.
- Push alerts use Firebase Cloud Messaging. They contain a fixed text and the notice ID, never a place, crop, name or note.
- SMS sits behind the same interface, with a mock sender until the pilot gate.
- Development and CI use a mock push sender, so nobody needs a Google account to build CultivOS.

## Alternatives

- **App inbox only:** no outside service, but farmers would miss dates.
- **Real SMS now:** best reach, but needs a paid provider and real phone numbers.

## Consequences

- Google learns that a device uses CultivOS and when it gets an alert, but not the content. Include this in the privacy review.
- Phones without Google services get no push alerts.
- Farmers without a smartphone get nothing until SMS works.
