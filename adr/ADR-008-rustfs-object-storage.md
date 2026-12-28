# ADR-008: RustFS for Development Object Storage

**Status:** Proposed · **Date:** 2026-12-28

## Context

The stack decision names MinIO. Commit `0cd851b`, on the unmerged branch for #30, replaces it with RustFS and gives the reason that MinIO no longer publishes official images. No record covered the change.

## Proposal

- Use RustFS in the development compose file.
- Use only the standard S3 API in application code, so the store can be replaced.
- Choose the production store separately, before the pilot.

## To confirm before acceptance

- Presigned uploads work with the AWS SDK for Java.
- Data survives container recreation and an image upgrade.
