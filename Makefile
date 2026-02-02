.PHONY: setup lint fmt typecheck test ci help

help:
	@echo "make setup   - install dependencies"
	@echo "make lint    - run ruff lint"
	@echo "make fmt     - run ruff format"
	@echo "make typecheck - run mypy"
	@echo "make test    - run tests"
	@echo "make ci      - run lint, typecheck, tests"

setup:
	uv sync --all-extras

lint:
	uv run ruff check .

fmt:
	uv run ruff format .

typecheck:
	uv run mypy .

test:
	uv run pytest -q

ci: lint typecheck test
