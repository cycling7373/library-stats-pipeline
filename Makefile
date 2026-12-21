.PHONY: up down psql fetch

up:
	docker compose up -d

down:
	docker compose down

psql:
	docker compose exec db sh -c 'psql -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"'

fetch:
	.venv/bin/python -m ingest
