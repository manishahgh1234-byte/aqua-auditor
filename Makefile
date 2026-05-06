.PHONY: setup run build test clean

# Variables
DOCKER_COMPOSE = docker compose
PYTHON = python

setup:
	@echo "Setting up virtual environment and installing dependencies..."
	$(PYTHON) -m venv .venv
	.venv/bin/pip install -r requirements.txt

run:
	@echo "Running the application with Docker Compose..."
	$(DOCKER_COMPOSE) up -d

build:
	@echo "Building Docker images..."
	$(DOCKER_COMPOSE) up --build -d

test:
	@echo "Running tests..."
	cd aqua-auditor-backend && pytest

clean:
	@echo "Cleaning up Docker containers and temporary files..."
	$(DOCKER_COMPOSE) down -v
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
