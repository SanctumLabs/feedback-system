############################################################
# Step 1: Setup the base image
############################################################

FROM python:3.13-slim AS base

ENV PYTHONFAULTHANDLER=1 \
    PYTHONHASHSEED=random \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

############################################################
# Step 2: Setup the builder image
############################################################
FROM base AS builder

ENV PIP_DEFAULT_TIMEOUT=100 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

# hadolint ignore=DL3008
RUN apt-get update \
    # hadolint ignore=SC1091
    && apt-get install -y --no-install-recommends build-essential git libpq5 libpq-dev postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.6.16 /uv /uvx /bin/

ENV PATH="/root/.local/bin/:$PATH"

COPY uv.lock pyproject.toml ./

# NOTE the below also installs alembic to be able to run migrations
# hadolint ignore=SC1091
RUN python -m venv /venv \
    && . /venv/bin/activate \
    && uv sync --locked \
    && uv pip install -r pyproject.toml \
    && uv pip install alembic 

############################################################
# Step 3: Build the final image
############################################################
FROM base AS app

ARG CONTAINER_USER_NAME=feedback-svc

# hadolint ignore=DL3008
RUN set -x \
    && addgroup --system ${CONTAINER_USER_NAME} || true \
    && adduser --system --disabled-login --ingroup ${CONTAINER_USER_NAME} --home /home/${CONTAINER_USER_NAME} --gecos "${CONTAINER_USER_NAME} user" --shell /bin/false  ${CONTAINER_USER_NAME} \
    && apt-get update \
    && apt-get install -y --no-install-recommends libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /venv/ /venv/
ENV PATH="/venv/bin:${PATH}"

# Ensure the user can access the venv binaries
RUN chmod -R a+rX /venv

COPY src/ ./

USER $CONTAINER_USER_NAME

ARG GIT_COMMIT_SHA
ARG GIT_COMMIT_SHORT_SHA
ARG GIT_BRANCH

ENV GIT_COMMIT_SHA=${GIT_COMMIT_SHA} \
    GIT_COMMIT_SHORT_SHA=${GIT_COMMIT_SHORT_SHA} \
    GIT_BRANCH=${GIT_BRANCH}

ENV PORT=8000

# Expose the application port
EXPOSE $PORT

CMD [ "uvicorn", "app.main:app", "--host", "0.0.0.0" ]
