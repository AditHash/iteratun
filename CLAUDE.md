# CLAUDE.md — IteraTūn

This file is the **source of truth** for any AI assistant (Claude, Copilot, Cursor, etc.) working on this codebase.
Read this fully before writing, editing, or suggesting any code.

---

## 1. What Is IteraTūn?

IteraTūn is an **open-source prompt version control and A/B testing platform** for AI applications.

Think of it as:
- **Git** → for your code
- **IteraTūn** → for your prompts

It lets developers version, compare, A/B test, and auto-evaluate LLM prompts in production — with zero changes to their existing LLM setup beyond a one-line SDK integration.

**Core value proposition:**
> Every serious AI team iterates prompts. Almost none do it with data or discipline. IteraTūn fixes that.

---

## 2. Project Owner

- **Name:** Aditya (AditHash)
- **GitHub:** [github.com/AditHash](https://github.com/AditHash)
- **Portfolio:** [adithash.in](https://adithash.in)
- **Contact:** adithash@proton.me

---

## 3. Tech Stack

### Backend (Primary — what you'll work on most)

| Layer | Technology | Version | Notes |
|---|---|---|---|
| Language | Python | 3.11+ | Primary language for all services |
| API Framework | FastAPI | Latest stable | Async first, use `async def` everywhere |
| ORM | SQLAlchemy 2.0 | Latest | Use async SQLAlchemy with asyncpg |
| Database | PostgreSQL | 15+ | Primary data store |
| Cache | Redis | 7+ | Sessions, rate limiting, pub/sub |
| Message Queue | Apache Kafka | 3.x | Async eval pipeline |
| Auth | OAuth2 + JWT | — | GitHub and Google OAuth via Authlib |
| Realtime | WebSockets | — | Built into FastAPI |
| Containerization | Docker + Docker Compose | — | All services containerized |
| Orchestration | Kubernetes | 1.28+ | Production deployment |

### SDK

| Layer | Technology | Notes |
|---|---|---|
| Language | Python | Published to PyPI as `iteratun` |
| HTTP Client | httpx | Async HTTP client |
| Package Manager | Poetry | Dependency management |

### Infrastructure

| Tool | Purpose |
|---|---|
| Docker Compose | Local development |
| Kubernetes (K8s) | Production deployment |
| Helm | K8s package management |
| Nginx | API Gateway / reverse proxy |
| GitHub Actions | CI/CD pipeline |

---

## 4. Repository Structure

```
iteratun/
│
├── services/                        # All backend microservices
│   ├── api/                         # Core FastAPI application
│   │   ├── main.py                  # FastAPI app entry point
│   │   ├── config.py                # Settings via pydantic-settings
│   │   ├── dependencies.py          # Shared FastAPI dependencies
│   │   │
│   │   ├── routers/                 # Route handlers (one file per domain)
│   │   │   ├── auth.py              # OAuth2 login, token refresh, logout
│   │   │   ├── prompts.py           # Prompt CRUD, versioning, rollback
│   │   │   ├── versions.py          # Version history, diffs
│   │   │   ├── ab_tests.py          # A/B test create, status, results
│   │   │   ├── scores.py            # Evaluation scores per version
│   │   │   └── ws.py                # WebSocket endpoints (dashboard)
│   │   │
│   │   ├── models/                  # SQLAlchemy ORM models
│   │   │   ├── user.py
│   │   │   ├── project.py
│   │   │   ├── prompt.py
│   │   │   ├── version.py
│   │   │   ├── ab_test.py
│   │   │   ├── ab_variant.py
│   │   │   ├── trace.py
│   │   │   └── score.py
│   │   │
│   │   ├── schemas/                 # Pydantic request/response schemas
│   │   │   ├── auth.py
│   │   │   ├── prompt.py
│   │   │   ├── version.py
│   │   │   ├── ab_test.py
│   │   │   └── score.py
│   │   │
│   │   ├── services/                # Business logic layer
│   │   │   ├── auth_service.py      # OAuth, JWT creation/validation
│   │   │   ├── prompt_service.py    # Versioning logic, diff computation
│   │   │   ├── ab_service.py        # Traffic splitting, winner detection
│   │   │   ├── kafka_producer.py    # Publish events to Kafka
│   │   │   └── redis_service.py     # Cache, pub/sub, rate limiting
│   │   │
│   │   ├── middleware/              # FastAPI middleware
│   │   │   ├── auth_middleware.py   # JWT validation on protected routes
│   │   │   ├── rate_limiter.py      # Redis-backed per-user rate limiting
│   │   │   └── logging_middleware.py
│   │   │
│   │   └── db/
│   │       ├── session.py           # Async DB session factory
│   │       └── migrations/          # Alembic migrations
│   │
│   └── eval_worker/                 # Kafka consumer — eval engine
│       ├── main.py                  # Worker entry point
│       ├── consumer.py              # Kafka consumer loop
│       ├── judge.py                 # LLM-as-judge scoring logic
│       └── scorer.py                # Score aggregation and storage
│
├── sdk/                             # Python SDK (pip install iteratun)
│   ├── iteratun/
│   │   ├── __init__.py
│   │   ├── client.py                # Main IteraTun client class
│   │   ├── models.py                # SDK data models
│   │   └── exceptions.py            # Custom SDK exceptions
│   ├── tests/
│   └── pyproject.toml
│
├── k8s/                             # Kubernetes manifests
│   ├── api-deployment.yaml
│   ├── eval-worker-deployment.yaml
│   ├── redis-deployment.yaml
│   ├── postgres-deployment.yaml
│   └── kafka-deployment.yaml
│
├── docker/                          # Dockerfiles per service
│   ├── api.Dockerfile
│   └── eval_worker.Dockerfile
│
├── docker-compose.yml               # Local dev — all services
├── docker-compose.test.yml          # Test environment
├── .env.example                     # Environment variable template
├── pyproject.toml                   # Root Python config
├── README.md                        # Public-facing documentation
└── CLAUDE.md                        # This file
```

---

## 5. Database Schema

### `users`
```sql
id            UUID PRIMARY KEY DEFAULT gen_random_uuid()
email         TEXT UNIQUE NOT NULL
name          TEXT
avatar_url    TEXT
provider      TEXT NOT NULL          -- 'github' or 'google'
provider_id   TEXT NOT NULL
created_at    TIMESTAMPTZ DEFAULT now()
updated_at    TIMESTAMPTZ DEFAULT now()
```

### `projects`
```sql
id            UUID PRIMARY KEY DEFAULT gen_random_uuid()
user_id       UUID REFERENCES users(id) ON DELETE CASCADE
name          TEXT NOT NULL
description   TEXT
api_key       TEXT UNIQUE NOT NULL   -- hashed, used for SDK auth
created_at    TIMESTAMPTZ DEFAULT now()
```

### `prompts`
```sql
id            UUID PRIMARY KEY DEFAULT gen_random_uuid()
project_id    UUID REFERENCES projects(id) ON DELETE CASCADE
name          TEXT NOT NULL          -- slug, e.g. "summarize-document"
description   TEXT
tags          TEXT[]
created_at    TIMESTAMPTZ DEFAULT now()

UNIQUE(project_id, name)
```

### `versions`
```sql
id            UUID PRIMARY KEY DEFAULT gen_random_uuid()
prompt_id     UUID REFERENCES prompts(id) ON DELETE CASCADE
version_num   INTEGER NOT NULL       -- 1, 2, 3 ... auto-incremented
content       TEXT NOT NULL          -- the actual prompt text
changelog     TEXT                   -- what changed and why
is_active     BOOLEAN DEFAULT false  -- only one active version per prompt
created_by    UUID REFERENCES users(id)
created_at    TIMESTAMPTZ DEFAULT now()

UNIQUE(prompt_id, version_num)
```

### `ab_tests`
```sql
id              UUID PRIMARY KEY DEFAULT gen_random_uuid()
prompt_id       UUID REFERENCES prompts(id) ON DELETE CASCADE
name            TEXT NOT NULL
status          TEXT DEFAULT 'running'   -- 'running', 'completed', 'stopped'
winner_version  UUID REFERENCES versions(id)
min_samples     INTEGER DEFAULT 100      -- min calls before winner detection
created_at      TIMESTAMPTZ DEFAULT now()
ended_at        TIMESTAMPTZ
```

### `ab_variants`
```sql
id          UUID PRIMARY KEY DEFAULT gen_random_uuid()
ab_test_id  UUID REFERENCES ab_tests(id) ON DELETE CASCADE
version_id  UUID REFERENCES versions(id)
split_pct   INTEGER NOT NULL             -- e.g. 50 means 50%
call_count  INTEGER DEFAULT 0
```

### `traces`
```sql
id              UUID PRIMARY KEY DEFAULT gen_random_uuid()
version_id      UUID REFERENCES versions(id)
ab_variant_id   UUID REFERENCES ab_variants(id)  -- nullable
prompt_text     TEXT NOT NULL            -- actual prompt sent
response_text   TEXT NOT NULL            -- LLM response received
model           TEXT                     -- e.g. 'gpt-4o', 'claude-3-5-sonnet'
latency_ms      INTEGER
input_tokens    INTEGER
output_tokens   INTEGER
created_at      TIMESTAMPTZ DEFAULT now()
```

### `scores`
```sql
id              UUID PRIMARY KEY DEFAULT gen_random_uuid()
trace_id        UUID REFERENCES traces(id) ON DELETE CASCADE
version_id      UUID REFERENCES versions(id)
relevance       FLOAT                    -- 0.0 to 1.0
instruction_following FLOAT
tone_consistency FLOAT
length_appropriateness FLOAT
overall         FLOAT                    -- weighted average
raw_judge_output TEXT                   -- full LLM judge response
created_at      TIMESTAMPTZ DEFAULT now()
```

---

## 6. Kafka Topics

| Topic | Producer | Consumer | Purpose |
|---|---|---|---|
| `trace.created` | API service | Eval worker | New trace captured → trigger evaluation |
| `score.completed` | Eval worker | API service | Score ready → push to WebSocket dashboard |
| `ab_test.updated` | API service | Eval worker | A/B test config changed → re-route traffic |

### Event Schema — `trace.created`
```json
{
  "trace_id": "uuid",
  "version_id": "uuid",
  "ab_variant_id": "uuid or null",
  "prompt_text": "string",
  "response_text": "string",
  "model": "gpt-4o",
  "created_at": "ISO8601"
}
```

### Event Schema — `score.completed`
```json
{
  "trace_id": "uuid",
  "version_id": "uuid",
  "scores": {
    "relevance": 0.92,
    "instruction_following": 0.88,
    "tone_consistency": 0.95,
    "length_appropriateness": 0.79,
    "overall": 0.89
  }
}
```

---

## 7. API Endpoints

### Auth
```
POST   /auth/github                  → redirect to GitHub OAuth
POST   /auth/google                  → redirect to Google OAuth
GET    /auth/callback/{provider}     → OAuth callback, returns JWT
POST   /auth/refresh                 → refresh access token
POST   /auth/logout                  → invalidate session in Redis
```

### Projects
```
POST   /projects                     → create project
GET    /projects                     → list user's projects
GET    /projects/{id}                → get project details
DELETE /projects/{id}                → delete project
POST   /projects/{id}/rotate-key     → rotate API key
```

### Prompts
```
POST   /prompts                      → create prompt (first version)
GET    /prompts                      → list prompts in project
GET    /prompts/{name}               → get prompt with active version
DELETE /prompts/{name}               → delete prompt and all versions
```

### Versions
```
POST   /prompts/{name}/versions      → push new version
GET    /prompts/{name}/versions      → list all versions
GET    /prompts/{name}/versions/{n}  → get specific version
POST   /prompts/{name}/rollback      → set a version as active
GET    /prompts/{name}/diff          → diff between two versions (query: v1, v2)
```

### A/B Tests
```
POST   /prompts/{name}/ab-tests      → create A/B test
GET    /prompts/{name}/ab-tests      → list A/B tests for prompt
GET    /prompts/{name}/ab-tests/{id} → get A/B test results
POST   /prompts/{name}/ab-tests/{id}/stop → stop running test
```

### Scores
```
GET    /prompts/{name}/scores        → get scores over time (query: version, from, to)
GET    /prompts/{name}/scores/summary → aggregated score summary per version
```

### Ingestion (SDK-facing)
```
GET    /sdk/prompts/{name}           → get active version (SDK fetch)
POST   /sdk/traces                   → submit a trace (SDK captures)
```

### WebSocket
```
WS     /ws/dashboard/{project_id}   → live score + A/B updates
```

---

## 8. Coding Conventions

### General Rules
- **Always use `async def`** for route handlers and service methods — this is an async-first codebase
- **Never use `time.sleep()`** — use `await asyncio.sleep()` instead
- **Never do blocking I/O in route handlers** — database calls, HTTP calls, file reads must all be awaited
- Use **type hints everywhere** — function parameters, return types, class attributes
- All business logic lives in `services/` — routers should only handle request/response, nothing else
- Routers call services. Services call models. Never the other way around.

### Naming Conventions
```python
# Files and modules → snake_case
prompt_service.py
ab_test.py

# Classes → PascalCase
class PromptService:
class ABTestRouter:

# Functions and variables → snake_case
async def get_active_version():
version_num = 1

# Constants → UPPER_SNAKE_CASE
MAX_VERSIONS_PER_PROMPT = 100
DEFAULT_SPLIT_PCT = 50

# Pydantic schemas → PascalCase with suffix
class PromptCreateRequest(BaseModel):
class VersionResponse(BaseModel):
class ABTestResultResponse(BaseModel):
```

### FastAPI Patterns
```python
# Always use dependency injection for DB sessions and auth
@router.get("/prompts/{name}")
async def get_prompt(
    name: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    redis: Redis = Depends(get_redis),
):
    return await prompt_service.get_active_version(db, name, current_user.project_id)

# Always return Pydantic schemas, never raw ORM models
@router.post("/prompts", response_model=PromptResponse, status_code=201)
```

### Error Handling
```python
# Use HTTPException with clear messages
from fastapi import HTTPException

raise HTTPException(status_code=404, detail="Prompt not found")
raise HTTPException(status_code=409, detail="Prompt name already exists in this project")
raise HTTPException(status_code=400, detail="A/B test already running for this prompt")

# Never swallow exceptions silently
# Always log before re-raising
import logging
logger = logging.getLogger(__name__)

try:
    result = await some_operation()
except SomeSpecificError as e:
    logger.error(f"Operation failed: {e}", exc_info=True)
    raise HTTPException(status_code=500, detail="Internal error")
```

### Database Patterns
```python
# Always use async sessions
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

# Prefer select() over query()
stmt = select(Prompt).where(Prompt.name == name, Prompt.project_id == project_id)
result = await db.execute(stmt)
prompt = result.scalar_one_or_none()

# Always commit after writes
await db.commit()
await db.refresh(instance)   # to get DB-generated fields back
```

---

## 9. Environment Variables

```env
# Application
APP_ENV=development                         # development | production
SECRET_KEY=your-secret-key-here            # JWT signing key
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=30

# Database
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/iteratun

# Redis
REDIS_URL=redis://localhost:6379/0

# Kafka
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
KAFKA_CONSUMER_GROUP=iteratun-eval-workers

# OAuth
GITHUB_CLIENT_ID=your-github-client-id
GITHUB_CLIENT_SECRET=your-github-client-secret
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
OAUTH_REDIRECT_BASE_URL=http://localhost:8000

# LLM (for eval judge)
JUDGE_LLM_PROVIDER=anthropic              # anthropic | openai
ANTHROPIC_API_KEY=your-key
OPENAI_API_KEY=your-key
JUDGE_MODEL=claude-3-5-haiku-20241022     # use a cheap model for scoring

# Rate Limiting
RATE_LIMIT_PER_MINUTE=60                  # per user per minute
SDK_RATE_LIMIT_PER_MINUTE=300             # SDK calls have higher limit
```

---

## 10. Local Development Setup

```bash
# 1. Clone the repo
git clone https://github.com/AditHash/iteratun
cd iteratun

# 2. Copy env file
cp .env.example .env
# Fill in your values

# 3. Start infrastructure (postgres, redis, kafka)
docker-compose up -d postgres redis kafka zookeeper

# 4. Install dependencies
cd services/api
pip install -e ".[dev]"

# 5. Run migrations
alembic upgrade head

# 6. Start the API
uvicorn main:app --reload --port 8000

# 7. Start the eval worker (separate terminal)
cd services/eval_worker
python main.py

# Full stack (everything at once)
docker-compose up -d
```

### Ports
| Service | Port |
|---|---|
| FastAPI | 8000 |
| PostgreSQL | 5432 |
| Redis | 6379 |
| Kafka | 9092 |
| Kafka UI | 8080 |

---

## 11. Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=services/api --cov-report=html

# Run specific test file
pytest tests/test_prompt_service.py

# Run only unit tests (no DB/Kafka needed)
pytest -m unit

# Run integration tests (requires docker-compose up)
pytest -m integration
```

### Test Structure
```
tests/
├── unit/
│   ├── test_prompt_service.py      # Test versioning logic
│   ├── test_ab_service.py          # Test traffic splitting
│   └── test_judge.py               # Test scoring logic
├── integration/
│   ├── test_prompt_api.py          # Full HTTP test via TestClient
│   ├── test_ab_test_api.py
│   └── test_ws.py                  # WebSocket test
└── conftest.py                     # Fixtures (test DB, mock Kafka, etc.)
```

### Testing Rules
- **Unit tests** must not touch DB, Redis, or Kafka — mock everything
- **Integration tests** use a dedicated test database — never the dev DB
- Every new feature must have at least one unit test before merging
- Use `pytest-asyncio` for async test functions

---

## 12. Eval Worker — How It Works

The eval worker is a separate Python process that:

1. Consumes `trace.created` events from Kafka
2. Builds a judge prompt using the captured prompt + response
3. Calls a cheap LLM (Claude Haiku / GPT-4o-mini) as judge
4. Parses the scores from the judge response
5. Saves scores to PostgreSQL
6. Publishes `score.completed` to Kafka
7. API service receives it and pushes to WebSocket dashboard

### Judge Prompt Template
```
You are an expert evaluator of LLM responses. Score the following on a scale of 0.0 to 1.0.

ORIGINAL PROMPT:
{prompt_text}

LLM RESPONSE:
{response_text}

Score on these 4 dimensions:
1. relevance: Does the response directly answer what the prompt asked?
2. instruction_following: Did it follow all instructions in the prompt?
3. tone_consistency: Is the tone appropriate and consistent?
4. length_appropriateness: Is the response length suitable for the task?

Return ONLY valid JSON:
{
  "relevance": 0.0,
  "instruction_following": 0.0,
  "tone_consistency": 0.0,
  "length_appropriateness": 0.0,
  "reasoning": "brief explanation"
}
```

---

## 13. SDK Design

The SDK (`pip install iteratun`) is the primary way users interact with IteraTūn.

### Design Principles
- **Minimal surface area** — as few methods as possible, as obvious as possible
- **Zero config** — works with just an API key
- **Non-blocking** — traces are sent async in the background, never slowing the user's app
- **Fail safe** — if IteraTūn is down, the SDK must never crash the user's app

### Core SDK Methods
```python
client = IteraTun(api_key="...")

# Core methods
client.push(name, content, changelog=None, tags=[])   → Version
client.get(name, version=None)                        → Version
client.rollback(name, to_version)                     → Version
client.diff(name, v1, v2)                             → Diff
client.ab_test(name, variants, split)                 → ABTest
client.get_scores(name, version=None)                 → List[Score]

# Internal (called automatically by get())
client._submit_trace(version_id, prompt, response, model, latency_ms)
```

---

## 14. A/B Testing — Traffic Splitting Logic

When a client calls `client.get("summarize-document")` and an A/B test is running:

```python
# In the API — sdk/prompts/{name} GET handler
if active_ab_test:
    # Deterministic split based on a session token
    # Same user always gets same variant (consistent experience)
    bucket = hash(request_header_x_session_id) % 100
    
    # e.g. split = [50, 50] → variant A if bucket < 50, else variant B
    cumulative = 0
    for variant in ab_test.variants:
        cumulative += variant.split_pct
        if bucket < cumulative:
            selected_version = variant.version
            break
```

**Key principle:** The same session always gets the same variant. This ensures a user doesn't see inconsistent behavior mid-session.

---

## 15. WebSocket — Live Dashboard

```python
# Connection flow
Client connects → WS /ws/dashboard/{project_id}
Server validates JWT from query param → ?token=...
Server registers connection in Redis (project_id → [ws_connections])

# When score.completed arrives from Kafka
Eval worker publishes to Kafka
API Kafka consumer receives it
Publishes to Redis channel: f"project:{project_id}:scores"
Redis pub/sub listener pushes to all registered WebSocket connections
```

---

## 16. Git Workflow

```bash
# Branch naming
feature/prompt-versioning
fix/ab-test-split-bug
chore/update-dependencies
docs/add-sdk-examples

# Commit messages (follow Conventional Commits)
feat: add rollback endpoint
fix: handle edge case when no active version exists
chore: add alembic migration for scores table
docs: update CLAUDE.md with websocket section
test: add unit tests for ab_service traffic splitting
```

---

## 17. What NOT To Do

- ❌ Never use `requests` library — use `httpx` (async)
- ❌ Never use `time.sleep()` — use `await asyncio.sleep()`
- ❌ Never put business logic in routers — it belongs in services
- ❌ Never commit `.env` files — use `.env.example` only
- ❌ Never use `SELECT *` queries — always select specific columns
- ❌ Never call the judge LLM synchronously in the API request path — always via Kafka
- ❌ Never return raw SQLAlchemy model objects from routes — always use Pydantic schemas
- ❌ Never hardcode API keys, secrets, or URLs — always use environment variables
- ❌ Never write a feature without a test — even one simple unit test is enough to start

---

## 18. Useful Commands

```bash
# Generate a new Alembic migration
alembic revision --autogenerate -m "add scores table"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1

# Check Kafka topics
docker exec -it kafka kafka-topics.sh --list --bootstrap-server localhost:9092

# Flush Redis (dev only — never production)
redis-cli FLUSHDB

# Watch Kafka messages on a topic
docker exec -it kafka kafka-console-consumer.sh \
  --bootstrap-server localhost:9092 \
  --topic trace.created \
  --from-beginning

# Build and push Docker image
docker build -f docker/api.Dockerfile -t iteratun-api:latest .

# Apply K8s manifests
kubectl apply -f k8s/
```

---

*Last updated by AditHash. If anything in this file is unclear or outdated, update it immediately.*
