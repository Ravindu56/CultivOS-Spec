# Events

## Topics

Names use `<entity>.<past-tense verb>`.

| Topic | Producer | Consumers | Phase |
|---|---|---|---|
| `user.registered` | identity-service | cultivation-service (notification) | 1 |
| `user.changed` | identity-service | cultivation-service (notification) | 1, Slice 2 |
| `field.changed` | field-service | cultivation-service | 1 |
| `field.deleted` | field-service | cultivation-service, ai-crop-service | 1 |
| `field.registered` | field-service | None yet | When a consumer exists |
| `crop.recommended` | ai-crop-service | None yet | When a consumer exists |
| `order.placed` | marketplace-service | cultivation-service (notification) | 2 |
| `payment.completed` | marketplace-service | cultivation-service (notification) | 2 |

In Slice 1, services read from each other through APIs with the farmer's token: ai-crop-service reads the field and crop history, and cultivation-service reads the field. The farmer is waiting for an answer, and this also applies the ownership check. Events are used only to tell other services that a field was changed or deleted.

Market and payment now share a service, so orders and payments coordinate in-process. No cross-service saga is needed for them.

The implementation plan uses other names, such as `field.created` and `crop.recommendation.ready`. The names above win because the code repository already documents them.

## Payload: `user.registered`

`userId`, `email`, `phone`, `fullName`, `preferredLanguage`, `roles`, `occurredAt`. `userId` is the CultivOS user ID and the message key. `email` may be null. It never contains a password or hash.

## Payload: `user.changed`

`eventId`, `userId`, `phone`, `preferredLanguage`, `status`, `version` and `occurredAt`. The key is `userId`. See the [Slice 2 design](slice-2-design.md#new-event).

## Payloads: field events

`field.changed` has `eventId`, `fieldId`, `ownerId`, `areaSquareMetres`, `districtId`, `agrarianAreaId`, `waterAreaId`, `version` and `occurredAt`. `field.deleted` has `eventId`, `fieldId`, `version` and `occurredAt`. The key is `fieldId`. Boundaries are never sent.

## Rules

- Consumers handle duplicates. Every event carries a unique `eventId`; this must be added to the payload in #19.
- Add fields freely. Renaming or removing one needs a new topic version.
- Producers use an outbox table, so an event is not lost when Kafka is down. [ADR-015](../adr/ADR-015-reliable-changes-across-services.md) replaces the "log and continue" rule in #19.
