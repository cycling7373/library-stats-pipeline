.PHONY: up down psql

up:
	docker compose up -d

down:
	docker compose down

psql:
	docker compose exec db sh -c 'psql -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"'
