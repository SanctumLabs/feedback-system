BIN_DIR = $(PWD)/bin
# make arguments that are defaulted
DOCKER_FILE ?= Dockerfile
DOCKER_IMAGE_TAG ?= feedback-service
DOCKER_CONTAINER_NAME ?= feedback-service

# Default database schema
DATABASE_SCHEMA ?= feedback

# Define colors
RED=\033[0;31m
GREEN=\033[0;32m
YELLOW=\033[0;33m
BLUE=\033[0;34m
# No Color
NC=\033[0m 

OSFLAG 				:=
ifeq ($(OS),Windows_NT)
	OSFLAG += -D WIN32
	ifeq ($(PROCESSOR_ARCHITECTURE),AMD64)
		OSFLAG += -D AMD64
	endif
	ifeq ($(PROCESSOR_ARCHITECTURE),x86)
		OSFLAG += -D IA32
	endif
else
	UNAME_S := $(shell uname -s)
	ifeq ($(UNAME_S),Linux)
		OSFLAG += -D LINUX
	endif
	ifeq ($(UNAME_S),Darwin)
		OSFLAG += -D OSX
	endif
		UNAME_P := $(shell uname -p)
	ifeq ($(UNAME_P),x86_64)
		OSFLAG += -D AMD64
	endif
		ifneq ($(filter %86,$(UNAME_P)),)
	OSFLAG += -D IA32
		endif
	ifneq ($(filter arm%,$(UNAME_P)),)
		OSFLAG += -D ARM
	endif
endif

################################################## Makefile Commands ########################################################

.PHONY: echoos
echoos: ## Checks the current OS
	@echo $(OSFLAG)

.PHONY: help
help: ## This help dialog describing all commands
	@IFS=$$'\n' ; \
	help_lines=(`fgrep -h "##" $(MAKEFILE_LIST) | fgrep -v fgrep | sed -e 's/\\$$//' | sed -e 's/##/:/'`); \
	printf "%-30s %s\n" "target" "help" ; \
	printf "%-30s %s\n" "------" "----" ; \
	for help_line in $${help_lines[@]}; do \
		IFS=$$':' ; \
		help_split=($$help_line) ; \
		help_command=`echo $${help_split[0]} | sed -e 's/^ *//' -e 's/ *$$//'` ; \
		help_info=`echo $${help_split[2]} | sed -e 's/^ *//' -e 's/ *$$//'` ; \
		printf '\033[36m'; \
		printf "%-30s %s" $$help_command ; \
		printf '\033[0m'; \
		printf "%s\n" $$help_info; \
	done

################################################## Setup Commands ########################################################

.PHONY: instal-git-hook
install-git-hooks:
	@echo "${GREEN} >>>> Installing Git hooks... ${NC}"
	cp ./githooks/prepare-commit-msg.sh .git/hooks/prepare-commit-msg
	cp ./githooks/pre-commit.sh .git/hooks/pre-commit
	cp ./githooks/pre-push.sh .git/hooks/pre-push

.PHONY: install
install: ## Download dependencies
	@echo "${GREEN} >>> Installing dependencies ${NC}"
	uv pip install -r pyproject.toml
	uv pip install -r pyproject.toml
	@echo "${GREEN} >>> Done installing dependencies ${NC}"

################################################## Commands ########################################################

PORT ?= 8000

.PHONY: run
run: ## Runs the project
	@echo "${GREEN} Running application on port $(PORT)${NC}"
	cd src && uvicorn app.main:app --host 0.0.0.0 --port $(PORT)

.PHONY: run-reload
run-reload: ## Runs the application with reload flag set
	@echo "${GREEN} Running application with reload set on port $(PORT) ${NC}"
	cd src && uvicorn app.main:app --host 0.0.0.0 --port $(PORT) --reload

.PHONY: shell
shell: ## Open a backend shell
	@echo "${GREEN} >>> Creating a shell environment <<< ${NC}"
	docker exec -i -t feedback-service bash

.PHONY: shell-psql
shell-psql: ## Open a psql shell
	@echo "${GREEN} >>> Creating a shell environment for psql <<< ${NC}"
	docker exec -i -t feedback-service-db psql -U feedback feedback-service

.PHONY: test
test: ## Run tests
	@echo "${GREEN} >>> Running tests ${NC}"
	pytest -s -o log_cli-=true -o log_cli_level=INFO -o cache_dir=/tmp src/tests/$(test)

.PHONY: test-integration
test-integration: ## Runs integration tests
	@echo "${GREEN} Running integration tests ${NC}"
	PYTHONPATH=. pytest -s -o log_cli-=true -o log_cli_level=INFO -o cache_dir=/tmp src/tests/integration

.PHONY: format
format: black ## Run auto-formatter

.PHONY: black
black: ## Run black auto-formatter
	uv run black src/app/ src/tests/

.PHONY: lint
lint: flake8 ## Run linter

.PHONY: flake8
flake8: ## Lint against flake8
	uv run flake8 src/app/ src/tests/

.PHONY: types
types: ## Run type checker
	uv run mypy src/app/ src/tests/

################################################## Database Commands ########################################################
.PHONY: migrateHistory
migrateHistory: ## Checks the migration history
	@echo "${GREEN} >>> Checking migration history <<< ${NC}"
	cd src && alembic history --verbose
	@echo "${GREEN} >>> Done checking migration history <<< ${NC}"

.PHONY: migrateCurrent
migrateCurrent: ## Checks the current migration status
	@echo "${GREEN} >>> Checking current migration status <<< ${NC}"
	cd src && alembic current
	@echo "${GREEN} >>> Done checking current migration status <<< ${NC}"

.PHONY: migrateBase
migrateBase: ## Stamps the database state
	@echo "${GREEN} >>>> Stamping database state <<<< ${NC}"
	cd src && alembic stamp base
	@echo "${GREEN} >>>> Done stamping database state <<<< ${NC}"

.PHONY: migrateCheck
migrateCheck: ## Checks the current migration status
	@echo "${GREEN} >>>> Checking current migration status <<<< ${NC}"
	cd src && alembic check
	@echo "${GREEN} >>>> Done checking current migration status <<<< ${NC}"

.PHONY: migrateUp
migrateUp: ## Migrate up
	@echo "${GREEN} >>>> Migrating up <<<< ${NC}"
	cd src && alembic upgrade head
	@echo "${GREEN} >>>> Done migrating up <<<< ${NC}"

.PHONY: migrateDown
migrateDownTo: ## Migrate down to a specific revision usage 'make migrateDown version="revision"'
	@echo "${GREEN} >>>> Migrating down to $(version) <<<< ${NC}"
	cd src && alembic downgrade base $(version)
	@echo "${GREEN} >>>> Done migrating down to revision ${version} <<<< ${NC}"

.PHONY: migrateUpTo
migrateUpTo: ## Migrate up to a specific revision usage 'make migrateUpTo version="revision"'
	@echo "${GREEN} >>>> Migrating up to revision ${version} <<<< ${NC}"
	cd src && alembic upgrade $(version)
	@echo "${GREEN} >>>> Done migrating up to revision ${version} <<<< ${NC}"

.PHONY: migrateDown
migrateDown: ## Migrate down to base usage 'make migrateDown' 
	@echo "${GREEN} >>>> Migrating down <<<< ${NC}"
	cd src && alembic downgrade base
	@echo "${GREEN} >>>> Done migrating down <<<< ${NC}"

.PHONY: migrateRevision
migrateRevision: ## Generate database migrations, usage 'make migrateRevision ARGS="message"'
	@echo "${GREEN} >>>> Generating database migration with message ${ARGS} <<<< ${NC}"
	cd src && alembic revision -m "$(ARGS)"
	@echo "${GREEN} >>>> Done generating migration revision with message ${ARGS} <<<< ${NC}"

.PHONY: migrateRevisionAuto
migrateRevisionAuto: ## Generate database migrations with auto generation, usage 'make migrateRevisionAuto ARGS="message"'
	@echo "${GREEN} >>>> Generating auto database migration with message ${ARGS} <<<< ${NC}"
	cd src && alembic revision --autogenerate -m "$(ARGS)"
	@echo "${GREEN} >>>> Done generating auto database migration revision with message ${ARGS} <<<< ${NC}"

.PHONY: migrateEnsureVersion
migrateEnsureVersion: ## Create the alembic version table if it doesn't exist already
	@echo "${GREEN} >>>> Checking alembic version table <<<< ${NC}"
	cd src && alembic ensure_version
	@echo "${GREEN} >>>> Done checking alembic version table <<<< ${NC}"

.PHONY: seed
seed: ## Wipe database and re-create with seed data
	@echo "${GREEN} >>>> Seeding database <<<< ${NC}"
	cd src && python -m app.commands.wipe_db
	cd src && alembic upgrade head
	cd src && python -m app.commands.seed

.PHONY: wipedb
wipedb: ## Wipe database
	@echo "${GREEN} >>>> Seeding database <<<< ${NC}"
	cd src && python -m app.commands.wipe_db

MIGRATION_SCRIPT_DIR ?= migrations/sql/migration.sql
.PHONY: generateSql
generateSql: ## generate SQL script for a given revision. The MIGRATION_SCRIPT_DIR is optional. Usage: make generateSql REVISION=revision MIGRATION_SCRIPT_DIR=migration.sql
	@echo "${GREEN} >>>> Generating SQL <<<< ${NC}"
	cd src && alembic upgrade $(REVISION) --sql > $(MIGRATION_SCRIPT_DIR)

.PHONY: dockerMigrate
dockerMigrateGenerate: ## Generate database migrations using Docker
	@if ! docker image inspect $(DOCKER_IMAGE_TAG) >/dev/null 2>&1; then \
		echo "${GREEN} >>>> Migrating up <<<< ${NC}"
		docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG); \
		echo "${GREEN} >>> Done building Docker image $(DOCKER_IMAGE_TAG) <<<< ${NC}"; \
	else \
		echo "${GREEN} >>> Migrating database <<<< ${NC}"; \
		docker exec -i -t $(DOCKER_IMAGE_TAG) alembic revision --autogenerate
		echo "${GREEN} >>>> Done migrating up <<<< ${NC}"
	fi

.PHONY: dockerMigrate
dockerMigrate: ## Run database migrations
	@if ! docker image inspect $(DOCKER_IMAGE_TAG) >/dev/null 2>&1; then \
		echo "${GREEN} >>> Building Docker image '$(DOCKER_IMAGE_TAG)' as it does not exist locally <<<< ${NC}"; \
		docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG); \
		echo "${GREEN} >>> Done building Docker image $(DOCKER_IMAGE_TAG) <<<< ${NC}"; \
	fi
	@if ! docker ps -a --format '{{.Names}}' | grep -q $(DOCKER_CONTAINER_NAME) >/dev/null 2>&1; then \
		echo "${GREEN} >>> Starting container '$(DOCKER_CONTAINER_NAME)' from image '$(DOCKER_IMAGE_TAG)' <<<< ${NC}"; \
		docker run -d --name $(DOCKER_CONTAINER_NAME) $(DOCKER_IMAGE_TAG); \
		echo "${GREEN} >>> Container $(DOCKER_CONTAINER_NAME) started <<<< ${NC}"; \
	elif ! docker ps --format '{{.Names}}' | grep -q $(DOCKER_CONTAINER_NAME) >/dev/null 2>&1; then \
		echo "${GREEN} >>> Starting existing container '$(DOCKER_CONTAINER_NAME)' <<<< ${NC}"; \
		docker start $(DOCKER_CONTAINER_NAME); \
	fi
	@echo "${GREEN} >>> Migrating database <<<< ${NC}"; \
	docker exec -i -t $(DOCKER_CONTAINER_NAME) alembic upgrade head; \
	echo "${GREEN} >>>> Done running migrations <<<< ${NC}"

.PHONY: dockerSeed
dockerSeed: ## Wipe database and re-create with seed data
	@if ! docker image inspect $(DOCKER_IMAGE_TAG) >/dev/null 2>&1; then \
		echo "${GREEN} >>> Building Docker image '$(DOCKER_IMAGE_TAG)' as it does not exist locally <<<< ${NC}"; \
		docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG); \
		echo "${GREEN} >>> Done building Docker image $(DOCKER_IMAGE_TAG) <<<< ${NC}"; \
		echo "${GREEN} >>>> Seeding database <<<< ${NC}" \
		docker exec -i -t $(DOCKER_IMAGE_TAG) python -m app.commands.wipe_db \
		docker exec -i -t $(DOCKER_IMAGE_TAG) alembic upgrade head \
		docker exec -i -t $(DOCKER_IMAGE_TAG) python -m app.commands.seed \
		echo "\n${GREEN} >>>> Done seeding database <<<< ${NC}"; \
	else \
		echo "${GREEN} >>>> Seeding database <<<< ${NC}" \
		docker exec -i -t $(DOCKER_IMAGE_TAG) python -m app.commands.wipe_db \
		docker exec -i -t $(DOCKER_IMAGE_TAG) alembic upgrade head \
		docker exec -i -t $(DOCKER_IMAGE_TAG) python -m app.commands.seed \
		echo "\n${GREEN} >>>> Done seeding database <<<< ${NC}"; \
	fi

################################################## Docker Commands ########################################################

.PHONY: createEnvFile
createEnvFile: ## Create an environment file
	@echo "${GREEN} >>>> Creating env file if it does not exist <<<< ${NC}"
	if [ ! -f .env ]; then cp .env.skel .env; fi
	@echo "${GREEN} >>>> Done creating env file <<<< ${NC}"

.PHONY: createDockerEnvFile
createDockerEnvFile: ## Create a docker environment file
	@echo "${GREEN} >>>> Creating docker env file if it does not exist <<<< ${NC}"
	if [ ! -f .env.docker ]; then cp .env.skel .env.docker; fi
	@echo "${GREEN} >>>> Done creating docker env file <<<< ${NC}"

buildDockerImage: ## Build Docker image
	@echo "${GREEN} >>>> Building Docker image <<<< ${NC}"
	docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG)
	@echo "${GREEN} >>>> Done building Docker image <<<< ${NC}"

.PHONY: runDocker
runDocker: buildDockerImage createDockerEnvFile ## Builds the docker image and runs it
	@echo "${GREEN} >>>> Running Docker container $(DOCKER_IMAGE_TAG) <<<< ${NC}"
	docker run --env-file .env.docker -t $(DOCKER_IMAGE_TAG)

.PHONY: runDockerDev
runDockerDev: createDockerEnvFile ## Runs the Docker container for the service in dev mode
	@echo "${GREEN} >>>> Running docker container in dev mode <<<< ${NC}"
	docker compose --profile app-dev up

# Reference: https://trivy.dev/latest/getting-started/
.PHONY: scanDocker
scanDocker: ## scans a docker image for vulnerabilities, but first it will build the image
	@if ! docker image inspect $(DOCKER_IMAGE_TAG) >/dev/null 2>&1; then \
		echo "${GREEN} >>> Building Docker image '$(DOCKER_IMAGE_TAG)' as it does not exist locally <<<< ${NC}"; \
		docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG); \

		echo "${GREEN} >>> Done building Docker image $(DOCKER_IMAGE_TAG), scanning for vulnerabilities <<<< ${NC}"; \
		docker run -v /var/run/docker.sock:/var/run/docker.sock -v ~/Library/Caches:/root/.cache/ aquasec/trivy image $(DOCKER_IMAGE_TAG); \
	else \
		echo "${GREEN} >>> Scanning Docker $(DOCKER_IMAGE_TAG) image for vulnerabilities <<<< ${NC}"; \
		docker run -v /var/run/docker.sock:/var/run/docker.sock -v ~/Library/Caches:/root/.cache/ aquasec/trivy image $(DOCKER_IMAGE_TAG); \
		echo "\n${GREEN}  >>> Done scanning docker image $(DOCKER_IMAGE_TAG) for vulnerabilities  <<<< ${NC}"; \
	fi

SCAN_PATH ?= ./
# Reference: https://trivy.dev/latest/getting-started/
.PHONY: scanForLibVulnerabilities
scanForLibVulnerabilities: ## scans the file system for library vulnerabilities. Defaults to the whole project, but can be set using SCAN_PATH variable, usage: 'make scanForLibVulnerabilities SCAN_PATH=./', the SCAN_PATH is optional
	@echo "${GREEN} >>> Scanning for library vulnerabilities in project path $(SCAN_PATH) <<<< ${NC}"
	docker run -v /var/run/docker.sock:/var/run/docker.sock -v ~/Library/Caches:/root/.cache/ aquasec/trivy fs $(SCAN_PATH)
	@echo "${GREEN} >>> Done scanning for library vulnerabilities in project path $(SCAN_PATH) <<<< ${NC}"

# See local hadolint install instructions: https://github.com/hadolint/hadolint

.PHONY: lintDocker
lintDocker: ## lints the Dockerfile
	@echo "${GREEN} >>>> Running lint checks on Dockerfile  <<<< ${NC}"
	docker run --rm -i -v hadolint.yaml:/.config/hadolint.yaml hadolint/hadolint < $(DOCKER_FILE)
	@echo "${GREEN} >>>> Done linting Dockerfile <<<< ${NC}"

.PHONY: runDockerContainer
runDockerContainer: createDockerEnvFile # Run the notification service Docker container
	@if ! docker image inspect $(DOCKER_IMAGE_TAG) >/dev/null 2>&1; then \
		echo "${GREEN} >>>> Building Docker Image $(DOCKER_IMAGE_TAG) <<<< ${NC}"; \
		docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG); \

		echo "${GREEN} Done building docker Image $(DOCKER_IMAGE_TAG), running container <<<< ${NC}"; \
		docker run --env-file .env.docker -t $(DOCKER_IMAGE_TAG); \
	else \
		echo "${GREEN} Running docker image $(DOCKER_IMAGE_TAG) <<<< ${NC}"; \
		docker run --env-file .env.docker -t $(DOCKER_IMAGE_TAG); \
	fi

# Ref: https://github.com/slimtoolkit/slim
.PHONY: slimDockerXray
slimDockerXray: ## Runs an xray command using slim on the docker image, usage: 'make slimDockerXray DOCKER_IMAGE_TAG=notification-svc', the DOCKER_IMAGE_TAG is optional
	@if ! docker image inspect $(DOCKER_IMAGE_TAG) >/dev/null 2>&1; then \
		echo ">>>${GREEN} Building Docker image '$(DOCKER_IMAGE_TAG)' as it does not exist locally <<<< ${NC}"; \
		docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG); \

		echo ">>> ${GREEN} Done building Docker image $(DOCKER_IMAGE_TAG), running Xray <<<< ${NC}"; \

		docker run -it --rm -v /var/run/docker.sock:/var/run/docker.sock dslim/slim xray $(DOCKER_IMAGE_TAG); \
	else \
		echo ">>>${GREEN} Running Xray Docker image '$(DOCKER_IMAGE_TAG)' <<<< ${NC}"; \
		docker run -it --rm -v /var/run/docker.sock:/var/run/docker.sock dslim/slim xray $(DOCKER_IMAGE_TAG); \
	fi

all: install lint lintDocker test
