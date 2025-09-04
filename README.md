# TestOps AI

Production-ready, multi-service AI-assisted test automation platform. Run API/UI tests on demand or via CI, collect logs & results, analyze failures locally with Ollama, and visualize everything in a modern dashboard.

## Quick Start

1. Prereqs: Docker, Docker Compose, optional Ollama running locally on `http://localhost:11434` with a model like `llama3` pulled.
2. Configure env: copy `.env.example` to `.env` and adjust if needed.
3. Start stack: `make up`
4. Seed demo data: `make seed`
5. Open UI: http://localhost:5173 (Backend: http://localhost:8000, AI: http://localhost:8081, Runner: http://localhost:8082)

Default users after `make seed`:
- admin@example.com / admin123 (admin)
- user@example.com / user123 (user)

## Services

- Backend (FastAPI): REST API, DB, JWT auth, runs orchestration.
- AI Analysis (FastAPI): Analyzes logs using Ollama (fallback heuristics included).
- Test Runner (Pytest + Selenium): Executes API & UI tests, streams results.
- Frontend (React + Vite + Tailwind): Dashboard, runs, details, AI insights.
- Postgres 15: `testops` database.

## Dev Flow

- `make up` / `make down` to start/stop services.
- `make lint`, `make fmt`, `make test` for quality gates.
- `docker compose logs -f backend` (or `ai-analysis`, `test-runner`, `frontend`) to inspect logs.

## Architecture

See `docs/architecture.md` (generated from the code structure). Four services with HTTP callbacks; structured to swap in a message queue later.

## CI/CD

GitHub Actions runs lint, type-checks, tests, and builds images on every PR. Badges included in this README (after first CI run in your repo).

## License

MIT — see `LICENSE`.
