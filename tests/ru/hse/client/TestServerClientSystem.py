import os
from pathlib import Path
import shutil
import socket
import subprocess
import time
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client


def _wait_for_server(process: subprocess.Popen, port: int, log_path: Path) -> None:
    deadline = time.monotonic() + 15
    ready_url = f"http://127.0.0.1:{port}/"
    while process.poll() is None and time.monotonic() < deadline:
        try:
            response = requests.get(ready_url, timeout=0.3)
        except (requests.ConnectionError, requests.Timeout):
            response = None
        if (
            response is not None
            and response.ok
            and response.text.startswith("Server is online.")
        ):
            return
        time.sleep(0.1)
    raise RuntimeError(
        f"Java server did not start:\n{log_path.read_text(errors='replace')}"
    )


def _stop_server(process: subprocess.Popen) -> None:
    if process.poll() is not None:
        return

    try:
        process.communicate("stop\n", timeout=5)
    except subprocess.TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_url(self, tmp_path_factory):
        external_url = os.getenv("SERVER_URL")
        if external_url:
            yield external_url
            return

        java = shutil.which("java")
        if java is None:
            pytest.fail("Java 21 is required to run the system tests.")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_workdir = tmp_path_factory.mktemp("java-server")
        log_path = server_workdir / "server.log"
        with socket.socket() as reservation:
            reservation.bind(("127.0.0.1", 0))
            port = reservation.getsockname()[1]

        with log_path.open("w", encoding="utf-8") as log:
            process = subprocess.Popen(
                [str(Path(java).resolve()), "-jar", str(jar), str(port)],
                cwd=server_workdir,
                stdin=subprocess.PIPE,
                stdout=log,
                stderr=subprocess.STDOUT,
                text=True,
            )
            try:
                _wait_for_server(process, port, log_path)
                yield f"http://127.0.0.1:{port}"
            finally:
                _stop_server(process)

    @pytest.fixture
    def client(self, server_url):
        return Client(server_url, None)

    def test_client_register_success(self, client):
        # arrange
        login = f"register_{uuid4().hex}"

        # act
        account = client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None
        client.logout(account)

    def test_client_login_success(self, client):
        # arrange
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        client.logout(account)

        # act
        account = client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None
        client.logout(account)

    def test_client_balance_after_deposit_and_withdrawal(self, client):
        # arrange
        account = client.register(f"balance_{uuid4().hex}", "somePassword")
        assert account is not None
        try:
            initial_balance = client.get_balance(account)

            # act
            deposit_balance = client.deposit(account, 80.0)
            withdrawal_balance = client.withdraw(account, 25.0)
            current_balance = client.get_balance(account)

            # assert
            assert deposit_balance == pytest.approx(initial_balance + 80.0)
            assert withdrawal_balance == pytest.approx(initial_balance + 55.0)
            assert current_balance == pytest.approx(initial_balance + 55.0)
        finally:
            client.logout(account)
