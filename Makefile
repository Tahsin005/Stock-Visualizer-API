PYTHON := ./venv/bin/python3

.PHONY: help db-up db-down db-logs up down logs ps migrate seed run shell

help:
	@echo "Available commands:"
	@echo "  make db-up     - Build and start SQLite web container (port 5555)"
	@echo "  make db-down   - Stop SQLite container"
	@echo "  make db-logs   - Tail SQLite container logs"
	@echo "  make up        - Build and start both db (5555) and api (8000)"
	@echo "  make down      - Stop all containers"
	@echo "  make logs      - Tail all container logs"
	@echo "  make ps        - Show running containers"
	@echo "  make migrate   - Run Django migrations (local venv)"
	@echo "  make seed      - Seed stocks/data.json if DB is empty (local venv)"
	@echo "  make run       - Run Django dev server (local venv, port 8000)"
	@echo "  make shell     - Open Django shell (local venv)"

db-up:
	docker compose up --build -d db

db-down:
	docker compose stop db && docker compose rm -f db

db-logs:
	docker compose logs -f db

up:
	docker compose up --build -d

down:
	docker compose down

logs:
	docker compose logs -f

ps:
	docker compose ps

migrate:
	$(PYTHON) manage.py migrate

seed:
	$(PYTHON) manage.py shell -c "from stocks.models import Stock; from django.core.management import call_command; (print(f'Database already has {Stock.objects.count()} records; skipping seed.') if Stock.objects.exists() else (call_command('load_json'), print(f'Seeded {Stock.objects.count()} stock records.')))"

run:
	$(PYTHON) manage.py runserver

shell:
	$(PYTHON) manage.py shell
