PYTHON ?= python3
PIP ?= pip3

help:
	@echo "Available targets:"
	@echo "  install        Install app dependencies"
	@echo "  dev            Run app locally with uvicorn"
	@echo "  lint           Run ruff linting"
	@echo "  test           Run tests with pytest"
	@echo "  migrate        Run alembic upgrade head"
	@echo "  revision       Create alembic revision with -m message, e.g., make revision m=\"msg\""
	@echo "  docker-up      Start docker-compose services"
	@echo "  docker-down    Stop docker-compose services"

install:
	$(PIP) install -r requirements-dev.txt

dev:
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

lint:
	ruff check .

format:
	ruff format .

test:
	pytest -q

migrate:
	alembic upgrade head

revision:
	@if [ -z "$(m)" ]; then echo "Provide message with m=\"message\""; exit 1; fi
	alembic revision -m "$(m)"

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down -v
