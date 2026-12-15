.PHONY: check fmt types test

check: fmt types test

fmt:
	uv run ruff format --check .
	uv run ruff check .

types:
	uv run mypy

test:
	uv run pytest