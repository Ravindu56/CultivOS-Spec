# Events

## Topics

Names use `<entity>.<past-tense verb>`.

| Topic | Producer | Consumers | Phase |
|---|---|---|---|
| `user.registered` | identity-service | cultivation-service (notification) | 1 |
| `field.registered` | field-service | ai-crop-service | 1 |
| `crop.recommended` | ai-crop-service | cultivation-service | 1 |
| `order.placed` | marketplace-service | cultivation-service (notification) | 2 |
| `payment.completed` | marketplace-service | cultivation-service (notification) | 2 |

Market and payment now share a service, so orders and payments coordinate in-process. No cross-service saga is needed for them.

The implementation plan uses other names, such as `field.created` and `crop.recommendation.ready`. The names above win because the code repository already documents them.

## Payload: `user.registered`

`userId`, `email`, `phone`, `fullName`, `preferredLanguage`, `roles`, `occurredAt`. `userId` is the CultivOS user ID and the message key. `email` may be null. It never contains a password or hash.

## Rules

- Consumers handle duplicates. Every event carries a unique `eventId`; this must be added to the payload in #19.
- Add fields freely. Renaming or removing one needs a new topic version.
- For the first version, #19 logs and continues when Kafka is unavailable, so an event can be lost. Use a transactional outbox before any event carries business-critical state, and before Phase 2 at the latest.
