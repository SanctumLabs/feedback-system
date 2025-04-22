from typing import Callable, cast
import os
from platform import system
from testcontainers.core.container import DockerContainer
from testcontainers.core.utils import inside_container


def get_container_host_ip_wrapper(container: DockerContainer) -> Callable[[], str]:
    # We monkeypatch the original `get_container_host_ip` because of a breaking change introduced in
    # https://github.com/testcontainers/testcontainers-python/pull/388/files
    # This MR removed the ability to detect the "real ip" of the host when running in DIND.
    # The following is a port of their `get_container_host_ip` prior to this change.

    def _get_container_host_ip() -> str:
        docker_client = container.get_docker_client()

        # infer from docker host
        host = docker_client.host()
        if not host:
            return "localhost"
        # see https://github.com/testcontainers/testcontainers-python/issues/415
        if host == "localnpipe" and system() == "Windows":
            return "localhost"

        # check testcontainers itself runs inside docker container
        if (
            inside_container()
            and not os.getenv("DOCKER_HOST")
            and not host.startswith("http://")
        ):
            # If newly spawned container's gateway IP address from the docker
            # "bridge" network is equal to detected host address, we should use
            # container IP address, otherwise fall back to detected host
            # address. Even it's inside container, we need to double check,
            # because docker host might be set to docker:dind, usually in CI/CD environment
            gateway_ip = docker_client.gateway_ip(container.get_wrapped_container().id)

            if gateway_ip == host:
                return cast(
                    str, docker_client.bridge_ip(container.get_wrapped_container().id)
                )
            return cast(str, gateway_ip)
        return cast(str, host)

    return _get_container_host_ip
