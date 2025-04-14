BIN_DIR = $(PWD)/bin
# make arguments that are defaulted
DOCKER_FILE ?= Dockerfile
DOCKER_IMAGE_TAG ?= bids-service
# default arguments for the proto command
PROTO_OUT_DIR ?= ./api/proto/gen/api/proto
PROTO_IN_DIR ?= ./api/proto/**/*.proto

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

################################################## Go Commands ########################################################

.PHONY: install
install: ## Download dependencies
	@echo "${GREEN} >>> Installing dependencies ${NC}"
	go mod download
	@echo "${GREEN} >>> Done installing dependencies ${NC}"

.PHONY: tidy
tidy: ## remove unused dependencies
	@echo "${GREEN} >>>> Tidying up dependencies ${NC}"
	go mod tidy -v
	@echo "${GREEN} >>>> Done tidying dependencies ${NC}"

.PHONY: run
run: ## Runs the project
	@echo "${GREEN} Running application ${NC}"
	cd cmd && CGO_ENABLED=0 go run main.go

# Database defaults

DATABASE_MIGRATION_PATH ?= ./internal/infra/database/postgresql/migrations
DATABASE_USER ?= bids-svc-user
DATABASE_PASSWORD ?= bids-svc-pass
DATABASE_NAME ?= bidsdb
DATABASE_HOST ?= localhost
DATABASE_PORT ?= 5433
DATABASE_SCHEMA ?= bid
MIGRATE_DIRECTION ?= up

.PHONY: shell
shell: ## Open a backend shell
	docker exec -i -t feedback-service bash

.PHONY: shell-psql
shell-psql: ## Open a psql shell
	docker exec -i -t feedback-service-db psql -U feedback feedback-service

.PHONY: migrations
migrations: ## Generate database migrations
	docker exec -i -t feedback-service alembic revision --autogenerate

.PHONY: run-migrations
run-migrations: ## Run database migrations
	docker exec -i -t feedback-service alembic upgrade head

.PHONY: seed
seed: ## Wipe database and re-create with seed data
	docker exec -i -t feedback-service python -m app.commands.wipe_db
	docker exec -i -t feedback-service alembic upgrade head
	docker exec -i -t feedback-service python -m app.commands.seed

.PHONY: test
test: ## Run tests
	poetry run pytest -s -o log_cli-=true -o log_cli_level=INFO -o cache_dir=/tmp src/tests/$(test)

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
	uv install
	uv run mypy src/app/ src/tests/

.PHONY: black
black: ## Run black auto-formatter
	uv run black src/app/ src/tests/

################################################## Docker Commands ########################################################

.PHONY: createEnvFile
createEnvFile: ## Create an environment file
	@echo "${GREEN} Creating env file if it does not exist ${NC}"
	if [ ! -f .env ]; then cp .env.example .env; fi
	@echo "${GREEN} Done creating env file ${NC}"

.PHONY: createDockerEnvFile
createDockerEnvFile: ## Create a docker environment file
	@echo "${GREEN} Creating docker env file if it does not exist ${NC}"
	if [ ! -f .env.docker ]; then cp .env.example .env.docker; fi
	@echo "${GREEN} Done creating docker env file ${NC}"

buildDockerImage: ## Build Docker image
	@echo "${GREEN} Building Docker image ${NC}"
	docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG)
	@echo "${GREEN} Done building Docker image ${NC}"

.PHONY: runDocker
runDocker: buildDockerImage createDockerEnvFile ## Builds the docker image and runs it
	@echo "${GREEN} Running Docker container $(DOCKER_IMAGE_TAG) ${NC}"
	docker run -t $(DOCKER_IMAGE_TAG)

.PHONY: runDockerDev
runDockerDev: createDockerEnvFile ## Runs the Docker container for the service in dev mode
	@echo "${GREEN} Running docker container in dev mode ${NC}"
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
		echo "\n${GREEN}  >>> Done scanning docker image $(DOCKER_IMAGE_TAG) for vulnerabilities ${NC}"; \
	fi

SCAN_PATH ?= ./
# Reference: https://trivy.dev/latest/getting-started/
.PHONY: scanForLibVulnerabilities
scanForLibVulnerabilities: ## scans the file system for library vulnerabilities. Defaults to the whole project, but can be set using SCAN_PATH variable, usage: 'make scanForLibVulnerabilities SCAN_PATH=./', the SCAN_PATH is optional
	@echo "Scanning for library vulnerabilities in project path $(SCAN_PATH)"
	docker run -v /var/run/docker.sock:/var/run/docker.sock -v ~/Library/Caches:/root/.cache/ aquasec/trivy fs --pkg-types library $(SCAN_PATH)
	@echo "Done scanning for library vulnerabilities in project path $(SCAN_PATH)"

# See local hadolint install instructions: https://github.com/hadolint/hadolint

.PHONY: lintDocker
lintDocker: ## lints the Dockerfile
	@echo "${GREEN} Running lint checks on Dockerfile ${NC}"
	docker run --rm -i -v hadolint.yaml:/.config/hadolint.yaml hadolint/hadolint < $(DOCKER_FILE)
	@echo "${GREEN} Done linting Dockerfile ${NC}"

.PHONY: runDockerContainer
runDockerContainer: createDockerEnvFile # Run the notification service Docker container
	@if ! docker image inspect $(DOCKER_IMAGE_TAG) >/dev/null 2>&1; then \
		echo "${GREEN} Building Docker Image $(DOCKER_IMAGE_TAG)"; \
		docker build -f $(DOCKER_FILE) . -t $(DOCKER_IMAGE_TAG); \

		echo "${GREEN} Done building docker Image $(DOCKER_IMAGE_TAG), running container ${NC}"; \
		docker run --env-file .env.docker -t $(DOCKER_IMAGE_TAG); \
	else \
		echo "${GREEN} Running docker image $(DOCKER_IMAGE_TAG) ${NC}"; \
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

################################################## Utility Commands ########################################################


################################################## Protobuf Commands ########################################################

.PHONY: bufGenerate
bufGenerate: ## Generates code from protobuf files 
	@echo "${GREEN} Generating gRPC API ${NC}"
	buf generate
	@echo "${GREEN} Done generating gRPC API ${NC}" 

.PHONY: bufDepUpdate
bufDepUpdate: ## Update Buf dependencies
	@echo "${GREEN} Updating Buf dependencies$ ${NC}" 
	buf dep update
	@echo ${GREEN} "Done updating Buf dependencies ${NC}" 

.PHONY: generateOpenApiDocs
generateOpenApiDocs: ## Generate OpenApi Docs
	@echo "${GREEN} Generating Open API Docs ${NC}"
	swag init --generalInfo main.go --dir cmd,api/rest/routes/service/v1/bids,api/rest/routes/monitoring/health --output api/openapi-spec
	@echo "${GREEN} Done Generating Open API Docs ${NC}"

all: install lint lintDocker test
