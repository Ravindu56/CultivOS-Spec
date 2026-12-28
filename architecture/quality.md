# Quality targets

## Performance

These come from the implementation plan and have not been measured.

| Measure | Target |
|---|---|
| Read API, 95th percentile | Under 300 ms |
| Write API, 95th percentile | Under 1 second |
| Crop recommendation | Under 5 seconds |
| Availability | 99.5% |

The plan also asks for 50,000 concurrent users in Phase 1, but its pilot has 200 farmers. Size the first release for the pilot and set a national figure from pilot data.

## Testing

- At least 80% line coverage, plus integration tests for critical paths.
- Integration tests use Testcontainers with the PostGIS image from the development compose file, not H2.
- Cross-service APIs and events need contract tests.

## Security

- Keep secrets out of the repository. Development defaults must be labelled as such.
- Never log passwords, tokens, one-time codes, national identity numbers or payment details.
- Scan dependencies and container images in CI before the pilot.
- Rate-limit sign-in, registration and one-time codes.

## Privacy

Phone numbers, national identity numbers and field locations are personal data. Use invented data until the [pilot gate](../product/roadmap.md#pilot-gate) is passed. The gate includes a review against the Personal Data Protection Act.

Planting plans are personal too. Show them to others only as totals of at least five farmers.

Encrypt national identity numbers and never put them in tokens, events, logs or documents.
