SHELL := /bin/bash

.PHONY: up down logs lint fmt test seed build

up:
	docker compose up -d --build

down:
	docker compose down -v

logs:
	docker compose logs -f --tail=200

lint:
	# Python
	docker compose run --rm backend ruff check .
	docker compose run --rm backend black --check .
	docker compose run --rm backend mypy .
	# Frontend
	docker compose run --rm frontend npm run lint

fmt:
	# Python
	docker compose run --rm backend ruff check --fix . || true
	docker compose run --rm backend black .
	# Frontend
	docker compose run --rm frontend npm run format

test:
	# Python services
	docker compose run --rm backend pytest --cov=app --cov-report=term-missing
	docker compose run --rm ai-analysis pytest --cov=app --cov-report=term-missing
	docker compose run --rm test-runner pytest -q

seed:
	docker compose exec backend python -m app.seed

build:
	docker compose build

