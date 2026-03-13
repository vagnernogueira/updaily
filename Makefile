IMAGE_NAME ?= updaily-app
CONTAINER_RUNTIME ?= docker
COMPOSE_CMD ?= $(CONTAINER_RUNTIME) compose
SERVICE ?= updaily

.PHONY: build up deploy down stop logs run-local

build:
	mkdir -p data/outputs
	$(COMPOSE_CMD) build

up:
	mkdir -p data/outputs
	$(COMPOSE_CMD) up --build

deploy: up

down:
	$(COMPOSE_CMD) down

stop: down

logs:
	$(COMPOSE_CMD) logs -f $(SERVICE)

run-local:
	mkdir -p data/outputs
	SQLITE_PATH=data/updaily.db OUTPUT_DIR=data/outputs python3 src/app.py
