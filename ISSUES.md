# IteraTun — Issues Log

A running log of problems hit during development and how they were resolved.

---

## [001] Prisma Python deprecated
**Phase:** DB setup
**Problem:** `prisma-client-py` is no longer maintained.
**Solution:** Switched to SQLAlchemy 2.0 + Alembic — industry standard, fully async, actively maintained.

---

## [002] Nested git repo from `uv init`
**Phase:** Project setup
**Problem:** `uv init backend` created its own `.git` folder inside `backend/`, making it a nested repo. Root `git add` failed.
**Solution:** `rm -rf backend/.git` to remove the nested repo, then staged from root.

---

## [003] Docker Desktop installation failed
**Phase:** Infrastructure
**Problem:** `C:\ProgramData\DockerDesktop must be owned by an elevated account`
**Solution:** Ran `takeown /f "C:\ProgramData\DockerDesktop" /r /d y /a` and `icacls ... /grant Administrators:F /t` in PowerShell as Administrator.

---

## [004] Docker Compose not reading root `.env`
**Phase:** Infrastructure
**Problem:** Postgres/Redis vars were blank — docker-compose wasn't picking up the `.env`.
**Solution:** Root `.env` only needed `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, `REDIS_PASSWORD`. Extra vars (Auth0, backend-specific) belong in `backend/.env` only.

---

## [005] `DATABASE_URL` with `+asyncpg` rejected by Prisma
**Phase:** DB setup (Prisma era)
**Problem:** Prisma only accepts `postgresql://`, not `postgresql+asyncpg://`.
**Solution:** N/A — switched away from Prisma entirely.

---

## [006] `@` in password breaks DATABASE_URL
**Phase:** DB setup
**Problem:** Password `postgres@123` contains `@`, which the URL parser treats as the host delimiter. Host becomes `123@localhost` which fails DNS.
**Solution:** URL-encode `@` as `%40` → `postgres%40123` in the URL.

---

## [007] `%` in DATABASE_URL breaks Alembic config parser
**Phase:** DB migration
**Problem:** `%40` in the URL contains `%`, which Python's `configparser` (used by Alembic) treats as an interpolation character and throws `ValueError`.
**Solution:** Escape `%` as `%%` when setting the URL in `env.py`:
```python
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL.replace("%", "%%"))
```

---

## [008] Old Prisma tables blocked Alembic migration
**Phase:** DB migration
**Problem:** Alembic autogenerate included DROP statements for old Prisma tables (`User`, `Project`, etc.) which had foreign key constraints. Migration failed with `DependentObjectsStillExistError`.
**Solution:** Reset the public schema in Postgres to wipe all tables cleanly:
```sql
DROP SCHEMA public CASCADE;
CREATE SCHEMA public;
```
Then deleted the bad migration file and regenerated a clean one.

---

## [009] markupsafe conflict from leftover Prisma install
**Phase:** SQLAlchemy setup
**Problem:** Prisma installed a broken version of `markupsafe` that didn't have the `escape` attribute. Alembic (which uses Mako) failed to import.
**Solution:** Killed the running uvicorn process (which was locking the `.venv`), then deleted and recreated the venv with `rm -rf .venv && uv sync`.
