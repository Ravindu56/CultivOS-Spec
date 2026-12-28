# ADR-015: Reliable Changes Across Services

**Status:** Accepted · **Date:** 2026-12-28

## Context

Registration changes two systems, and changing a field affects plans in another service. Either can fail halfway. Undoing a step can also fail, and events sent straight to Kafka are lost if it is down.

## Decision

- Save locally first, then finish the remote step. An interrupted operation resumes on retry or through a background job.
- Services write events to an outbox table in the same transaction as the change.
- Consumers skip repeated events and ignore older versions.

## Alternatives

- **Undo the remote step:** the undo can fail too, leaving an account nobody owns.
- **Log and continue when Kafka is down:** simpler, but plans could stay wrong without anyone noticing.

## Consequences

- Farmers can safely repeat any request.
- Other services see changes a moment later, not at once.
- Each producing service needs a small sending job, and its delay must be monitored.
