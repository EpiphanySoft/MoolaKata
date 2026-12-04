"""The image's health check, `moolakata health` (requirements S13.6), against a real listener on
this machine: what it asks, what it takes as alive, and what it says either way."""

import argparse
import json
import socket
import ssl
import threading
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from moolakata import main
from moolakata.listener import self_signed


@contextmanager
def listening(code: int, body: bytes, tls_dir=None):
    """A server on a free loopback port answering every GET with `code` and `body`, over TLS
    with a self-signed certificate when `tls_dir` is given; yields its port."""

    class Answer(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(code)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Answer)
    if tls_dir is not None:
        cert, key = self_signed(tls_dir, ["moolakata.home"])
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(cert, key)
        httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield httpd.server_address[1]
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join()


def health(tmp_path, mode: str, port: int) -> int:
    toml = tmp_path / "moolakata.toml"
    toml.write_text(
        f'[server]\nmode = "{mode}"\nhost = "127.0.0.1"\nport = {port}\n'
        f'[paths]\ndata = "{tmp_path / "data"}"\nbackups = "{tmp_path / "backups"}"\n'
    )
    return main.cmd_health(argparse.Namespace(config=str(toml)))


def status(name: str) -> bytes:
    return json.dumps({"status": name}).encode()


def test_in_tls_mode_the_check_asks_over_https_taking_the_servers_self_signed_certificate(
    tmp_path, capsys
):
    """S13.3, S13.6: a `tls` server serves its own self-signed certificate unless given one, so
    the check asks it over https and takes that certificate; it prints the answer."""
    with listening(200, status("ok"), tls_dir=tmp_path / "tls") as port:
        assert health(tmp_path, "tls", port) == 0
    assert capsys.readouterr() == ("ok\n", "")


def test_in_proxy_mode_the_check_asks_over_http_and_prints_a_locked_servers_answer(
    tmp_path, capsys
):
    """S13.6: a locked server answers 503 `locked`; it is alive, and the answer is printed."""
    with listening(503, status("locked")) as port:
        assert health(tmp_path, "proxy", port) == 0
    assert capsys.readouterr() == ("locked\n", "")


@pytest.mark.parametrize("mode", ["proxy", "tls"])
def test_with_nothing_answering_the_check_fails_saying_why_on_stderr(tmp_path, capsys, mode):
    """S13.6: nothing answering is unhealthy, exit 1 (an image health check's one failing
    code), with why on stderr and nothing on stdout, where only an answer goes. A socket bound
    but not listening refuses the connection."""
    with socket.socket() as held:
        held.bind(("127.0.0.1", 0))
        assert health(tmp_path, mode, held.getsockname()[1]) == 1
    out, err = capsys.readouterr()
    assert out == ""
    assert err.startswith("unhealthy: ") and err.strip() != "unhealthy:", err


def test_something_else_answering_fails_the_check_naming_its_status_on_stderr(tmp_path, capsys):
    """S13.6: an answer that isn't the server's (a proxy's 502 page) is unhealthy, exit 1, with
    what answered on stderr."""
    with listening(502, b"<html>bad gateway</html>") as port:
        assert health(tmp_path, "proxy", port) == 1
    assert capsys.readouterr() == ("", "unhealthy: /healthz answered 502\n")
