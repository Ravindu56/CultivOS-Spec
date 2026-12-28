# API contracts

One OpenAPI file for each service, named `<service>.yaml`. None exist yet. Paths start with `/api/v1`. The mobile app is built against these files, so a breaking change needs a new path version.

identity-service currently exposes these paths under `/api/v1/auth`:

| Method | Path | Access | Future |
|---|---|---|---|
| POST | `/register` | Public | Kept |
| POST | `/login` | Public | Removed by #31 |
| POST | `/refresh` | Public | Removed by #31 |
| GET | `/me` | Signed in | Kept |
| GET | `/admin-only` | Super admin | Temporary test endpoint |
