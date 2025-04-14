FROM python:3.13-slim as base

ENV PYTHONFAULTHANDLER=1 \
    PYTHONHASHSEED=random \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

FROM base as builder

ENV POETRY_VERSION=1.8.2 \
    POETRY_NO_INTERACTION=true \
    POETRY_VIRTUALENVS_CREATE=false \
    PIP_DEFAULT_TIMEOUT=100 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential git libpq-dev \
    && rm -rf /var/lib/apt/lists/* \
    && pip install "poetry==$POETRY_VERSION"

COPY poetry.lock pyproject.toml ./

# hadolint ignore=SC1091
RUN python -m venv /venv \
    && . /venv/bin/activate \
    && poetry install \
        --no-interaction \
        --no-ansi \
        --no-root

FROM base as app

ARG CONTAINER_USER_NAME=feedback-svc

RUN set -x \
    && addgroup --system ${CONTAINER_USER_NAME} || true \
    && adduser --system --disabled-login --ingroup ${CONTAINER_USER_NAME} --home /home/${CONTAINER_USER_NAME} --gecos "${CONTAINER_USER_NAME} user" --shell /bin/false  ${CONTAINER_USER_NAME} \
    && apt-get update \
    && apt-get install -y --no-install-recommends libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /venv/ /venv/
ENV PATH="/venv/bin:${PATH}"

COPY src/ ./

USER $CONTAINER_USER_NAME

ARG GIT_COMMIT_SHA
ARG GIT_COMMIT_SHORT_SHA
ARG GIT_BRANCH

ENV GIT_COMMIT_SHA=${GIT_COMMIT_SHA} \
    GIT_COMMIT_SHORT_SHA=${GIT_COMMIT_SHORT_SHA} \
    GIT_BRANCH=${GIT_BRANCH}

CMD [ "uvicorn", "app.main:app", "--host", "0.0.0.0" ]
