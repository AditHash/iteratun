# IteraTun — Project Status

## Phases

### Phase 1 — Infrastructure ✅
- [x] Docker Compose — Postgres, Redis, Kafka (KRaft)
- [x] Root `.env` for docker-compose
- [x] All services healthy

### Phase 2 — FastAPI Skeleton ✅
- [x] `app/main.py` — FastAPI app with lifespan, CORS
- [x] `app/config.py` — all env vars via pydantic-settings
- [x] `GET /health` working
- [x] uv for dependency management

### Phase 3 — Database ✅
- [x] Switched to Prisma (replaced SQLAlchemy + Alembic)
- [x] `prisma/schema.prisma` — all 8 models defined
- [x] Initial migration applied — all tables created in Postgres

### Phase 4 — Auth ✅
- [x] Auth0 tenant + app created (`dev-mi1un3kyfmkrmqtn.us.auth0.com`)
- [x] Auth0 API resource created (`iteratun-api`)
- [x] JWT validation via `auth_middleware.py` (JWKS + python-jose)
- [x] `get_current_user` dependency — validates token + upserts user in DB
- [x] `GET /auth/me` endpoint
- [ ] Frontend Auth0 login (Phase 7)

### Phase 5 — Core API Routes 🔲
- [ ] `POST   /projects` — create project
- [ ] `GET    /projects` — list projects
- [ ] `GET    /projects/{id}` — get project
- [ ] `DELETE /projects/{id}` — delete project
- [ ] `POST   /projects/{id}/rotate-key` — rotate API key
- [ ] `POST   /prompts` — create prompt
- [ ] `GET    /prompts` — list prompts
- [ ] `GET    /prompts/{name}` — get prompt with active version
- [ ] `DELETE /prompts/{name}` — delete prompt
- [ ] `POST   /prompts/{name}/versions` — push new version
- [ ] `GET    /prompts/{name}/versions` — list versions
- [ ] `GET    /prompts/{name}/versions/{n}` — get specific version
- [ ] `POST   /prompts/{name}/rollback` — set active version
- [ ] `GET    /prompts/{name}/diff` — diff two versions
- [ ] `POST   /prompts/{name}/ab-tests` — create A/B test
- [ ] `GET    /prompts/{name}/ab-tests` — list A/B tests
- [ ] `GET    /prompts/{name}/ab-tests/{id}` — get results
- [ ] `POST   /prompts/{name}/ab-tests/{id}/stop` — stop test
- [ ] `GET    /prompts/{name}/scores` — scores over time
- [ ] `GET    /prompts/{name}/scores/summary` — aggregated summary

### Phase 6 — SDK-facing Endpoints 🔲
- [ ] `GET  /sdk/prompts/{name}` — get active version (with A/B split logic)
- [ ] `POST /sdk/traces` — submit a trace

### Phase 7 — Eval Worker + Kafka 🔲
- [ ] Kafka producer in API (`kafka_producer.py`)
- [ ] Eval worker service (`services/eval_worker/`)
- [ ] Kafka consumer loop
- [ ] LLM-as-judge scoring (Claude Haiku)
- [ ] Score storage + `score.completed` event

### Phase 8 — WebSocket Dashboard 🔲
- [ ] `WS /ws/dashboard/{project_id}`
- [ ] Redis pub/sub listener
- [ ] Live score + A/B updates to frontend

### Phase 9 — Frontend 🔲
- [ ] Auth0 React SDK integration
- [ ] Dashboard UI
- [ ] Prompt version history view
- [ ] A/B test results view
- [ ] Live score feed via WebSocket

### Phase 10 — Python SDK 🔲
- [ ] `pip install iteratun`
- [ ] `client.push()`, `client.get()`, `client.rollback()`
- [ ] Background trace submission
- [ ] Fail-safe (never crash user's app)

---

## Stack
| Layer | Technology |
|---|---|
| Backend | FastAPI + Python 3.14 |
| ORM | Prisma (prisma-client-py) |
| Database | PostgreSQL 15 |
| Cache | Redis 7 |
| Queue | Apache Kafka 3.7 (KRaft) |
| Auth | Auth0 (JWT validation) |
| Frontend | Vite + React + TypeScript |
| Package manager | uv (backend), npm (frontend) |
| Containers | Docker Compose (dev) |

## Last Commit
`feat: initial project setup` — infrastructure, Prisma schema, auth wired up
