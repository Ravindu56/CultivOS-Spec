# Slice 1 data model

PostgreSQL. Each table belongs to one service, and no service reads another's tables. IDs are UUIDs and times are `timestamptz` unless noted. Every editable row has an integer `version` for conflict checks.

Choice lists such as crop and water source are text, checked by the service instead of the database, because the survey may change them. The app must show an unknown value as "other" instead of failing.

`owner_id` is always the CultivOS user ID from the token. It has no foreign key, because users live in another service.

## identity-service, schema `identity`

| Table | Main columns | Constraints |
|---|---|---|
| `users` | `id`, `phone`, `email` null, `full_name`, `preferred_language`, `status`, `idp_user_id` null, `cultivos_number`, `idp_sync_needed`, `version`, `created_at`, `updated_at` | Unique `phone`, `email`, `idp_user_id`, `cultivos_number` |
| `roles`, `user_roles` | As today, plus `granted_by` null and `granted_at` | Primary key user and role |
| `number_sequence` | `year`, `last_value` | Primary key `year`; the row is locked while a number is issued |
| `outbox` | See below | |

`idp_sync_needed` is true while a profile change has not reached the identity provider. `status` is `PROVISIONING`, `ACTIVE` or `SUSPENDED`. The migration in #31 moves today's tables from `public`, drops `password_hash` and allows a null email. Existing development users have no identity provider account, so reset the development database.

## field-service, schema `registry`

| Table | Main columns | Constraints |
|---|---|---|
| `area` | `id`, `type`, `name_en`, `name_si`, `name_ta`, `parent_id` null, `active` | Foreign key `parent_id` |
| `field` | `id`, `owner_id`, `name`, `boundary geometry(Polygon, 4326)`, `area_square_metres`, `land_type`, `climatic_zone`, `water_source`, `district_id`, `agrarian_area_id`, `water_area_id` null, `tenure` null, `stated_size_value` null, `stated_size_unit` null, `version`, `created_at`, `updated_at` | Foreign keys to `area`; valid boundary; both stated size columns or neither; index on `owner_id, created_at`; spatial index on `boundary` |
| `soil_record` | `id`, `field_id`, `tested_on`, `source`, `ph`, `nitrogen`, `phosphorus`, `potassium`, `created_at` | Deleted with the field; at least one value |
| `outbox` | See below | |

The area comes from PostGIS as `ST_Area(boundary::geography)`.

## ai-crop-service, schema `recommendation`

| Table | Main columns | Constraints |
|---|---|---|
| `recommendation` | `id`, `field_id`, `owner_id`, `season`, `season_year`, `rules_version`, `test_data`, `inputs jsonb`, `result jsonb`, `created_at` | Never changed; index on `field_id, created_at` |
| `deleted_field` | `field_id`, `deleted_at` | Primary key `field_id`; a late event or answer cannot bring a deleted field back |

`inputs` keeps what the result was based on, without the boundary.

## cultivation-service, schema `cultivation`

| Table | Main columns | Constraints |
|---|---|---|
| `field_copy` | `field_id`, `owner_id`, `area_square_metres`, `district_id`, `agrarian_area_id`, `water_area_id` null, `field_version` | Primary key `field_id` |
| `crop_history` | `field_id`, `season_year`, `season`, `crop` | Primary key on all four |
| `planting_plan` | `id`, `owner_id`, `field_id`, `season_year`, `season`, `crop`, `area_square_metres`, `needs_review`, `version`, `updated_at` | Foreign key `field_copy`; one plan per field, season year, season and crop |
| `totals_run` | `id`, `finished_at`, `live` | At most one live run |
| `planting_total` | `run_id`, `area_id` null, `season_year`, `season`, `crop` null, `farmer_count`, `hectares`, `hidden` | Unique on run, area, season and crop, treating nulls as equal; deleted with the run |
| `consumed_event` | `event_id`, `consumed_at` | Primary key `event_id` |
| `deleted_field` | `field_id`, `deleted_at` | Primary key `field_id`; a late event or answer cannot bring a deleted field back |

A row with no crop holds the overall farmer count, and a row with no area is the whole country. Keep the last seven runs.

## Outbox

`id` (used as `eventId`), `sequence` (increasing number), `topic`, `message_key`, `payload jsonb`, `created_at`, `sent_at` null. Rows are sent in `sequence` order and deleted seven days after sending.

## Schema changes

Spring services use Flyway. ai-crop-service uses Alembic, because it is written in Python. In both, released migrations are never edited.
