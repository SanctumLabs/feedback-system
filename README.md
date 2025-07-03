# Feedback service

Captures user feedback on the platform

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing
purposes. See deployment for notes on how to deploy the project on a live system.

### Pre-requisites

Any editor of your choice can be used for this application.

1. [Python](https://www.python.org)

   This project has been built with Python 3.8. Ensure that you install this version of Python as outlined in the
   link provided [here](https://www.python.org/downloads/)

2. [Pip](https://pip.pypa.io/en/stable/)

   This is a package manager for Python applications and will be useful when handling dependencies
   for this application. Installations instructions can be found in the link int the title.

3. [UV](https://docs.astral.sh/uv/)

   An awesome dependency management tool for Python and is highly recommended. This is the preferred
   tool of choice for this project. This allows use to separate between dev dependencies and dependencies

4. [Docker](https://www.docker.com/)

   This will be used when containerizing the application for running in a SOA(Service Oriented Architecture). This is
   used especially when deployment. Allows this application to run in any environment with minimal configuration.

First of, create a `.env` file from [.env.skel](.env.skel) which will contain environment variables for
configurations. This file is not checked into VCS(Version Control System).

> Typically Application port will be set to a default of 8000, but if you prefer a different port to use, you can set
> that in the environment variable

## Installing

You will first need to install the dependencies as specified in the [pyproject](pyproject.toml) file by running:

```shell
uv venv
```

This creates a virtual environment at the directory `.venv`.

Then run the below command

```shell
uv pip install -r pyproject.toml
```

Or

```shell
make install
```

> This is a convenience wrapper around `uv install -r pyproject.toml` command

The [Makefile](Makefile) contains commands that are used in the project. You can run `make help` to view a list of all the possible commands

## Running the application

In order to run the application, we need to first run docker containers specified in
the [docker compose file](docker-compose.yml). This specifies services that are used by the application while it runs
such as:

1. [Postgres](https://www.postgresql.org/)

To get more details about the architecture of the project, consult the documentation as
specified [here](docs/Architecture.md).

Steps to run the project include:

1. Start by first running the docker containers of the above services

   These services have been split into different profiles as stated in the
   doc [here](https://docs.docker.com/compose/profiles/). In order to run all the services at once, one can use make to
   conveniently run all the services:

   ```shell
    make start-docker
   ```

2. Next, run migration script to setup the database schema:

   ```shell
   make migrateUp
   ```

3. Next, run the application with:

   ```shell
    make run
    ```

   Or

    ```shell
    make run-reload
    ```

   > Runs the application watching for changes in the [app](app) directory

To run the application in a docker container use the below commands:

`docker build -t <NAME_OF_IMAGE>:<VERSION> .`
OR
`docker build -t <NAME_OF_IMAGE>:<VERSION> -f Dockerfile`

Or you can use the `make` command to build the image:

```shell
make buildDockerImage
```

> This by default with tag the image to `latest` and will default the image name to `feedback-service` unless specified

First build the image and tag it with a name, the suffix is optional, notice the dot (.)

Then now you can run the application in the container and expose ports to the host

`docker run -it -p <HOST_PORT>:8000 <NAME_OF_IMAGE>`

Or using `make`

```shell
make runDockerContainer
```

Run the application container binding the container port to a host port.

The host port can be whatever you like as long as it is not a reserved host port (e.g, running linux services, if on
Linux). However, the container port (8000) is a must as the container exposes that port (This can be changed from
the [Dockerfile](./Dockerfile))

Ideally, this will be a representation of what will run in production in a single container(pod) in a kubernetes
cluster.

## Running tests

The application tests can be found [here](tests) split into sub folders
for [unit tests](tests/unit), [integration tests](tests/integration) and [end-to-end tests](tests/e2e). These tests can
be run like below:

```shell
make test-unit
```

> Runs unit tests

```shell
make test-integration
```

> Runs integration tests

```shell
make test-e2e
```

> Runs end-to-end tests
> Note, that running e2e tests is a little more complicated, as it involves spinning up docker containers, This is documented in the [testing doc](docs/Testing.md)

```shell
make test
```

> Runs all the tests

## API Documentation

API Documentation is generated with OpenAPI and can be accessed on the URL <http://127.0.0.1:8000/docs> while running the
application locally.

## Built with

This application has been built with the following tools:

- [Python +3.10](https://www.python.org/). Programming Language
- [FastAPI](https://fastapi.tiangolo.com/). Web framework
- [tenacity](https://tenacity.readthedocs.io/en/latest/). Retrying library
