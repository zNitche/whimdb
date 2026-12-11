import pytest
import time
from tests.modules import get_server, get_client


@pytest.fixture(scope="module")
def server():
    client = get_client()
    server_process = get_server()

    start_time = time.time()
    timeout_time = 5

    # wait for server to come online
    while True:
        try:
            if not server_process.is_alive():
                raise Exception("whimdb server is not alive")

            res = client.echo()

            if res:
                break

        except ConnectionRefusedError:
            pass

        time.sleep(1)
        current_time = time.time()

        if current_time > start_time + timeout_time:
            raise TimeoutError("can't connect to whimdb server")

    try:
        yield
    finally:
        server_process.terminate()
        server_process.join(timeout=5)

        assert not server_process.is_alive(), "server process leak"


@pytest.fixture(scope="function")
def client():
    return get_client()
