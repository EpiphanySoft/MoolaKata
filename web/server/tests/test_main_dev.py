"""Dev mode as the `moolakata` command sets it up (requirements S17.7): where a dev server keeps
what it writes, what it listens on, what refuses it, and that only it plants the seed users."""

from pathlib import Path

import pytest

from moolakata import main, paths, runtime
from moolakata.config import Config, RefuseStart


def test_a_dev_server_keeps_everything_it_writes_under_its_folder_and_listens_where_told(tmp_path):
    """S17.7: data, backups and mail in the dev folder (emails in its `mail/`), and S13.3's host
    commands reach it over a socket there too (`run/sock`), never `/run/moolakata`. It serves
    TLS with its own certificate on the address, port and names it is given."""
    config = main.dev_config(
        37375, stubs=True, peer=False, base=tmp_path, listen="10.0.0.5", hostnames=("box.lan",)
    )
    assert config == Config(
        name="dev",
        mode="tls",
        data_dir=tmp_path / "data",
        backup_dir=tmp_path / "backups",
        host="10.0.0.5",  # one address of the machine, not the default every interface
        port=37375,
        dev=True,
        stubs=True,
        mail_folder=tmp_path / "mail",
        cert_names=("box.lan",),
        socket_path=tmp_path / "run" / "sock",
    )
    assert main.dev_config(37373, stubs=False, peer=False, base=tmp_path).stubs is False


@pytest.mark.parametrize(
    "peer, name, folder", [(False, "dev", ".dev"), (True, "dev-peer", ".dev-peer")]
)
def test_with_no_folder_given_a_dev_server_and_its_peer_each_use_their_own_in_web(
    peer, name, folder
):
    """S17.7 and web/dev.md: `web/.dev` by default, `web/.dev-peer` for the second server that
    links are tried against, each named for itself; both are folders git ignores."""
    config = main.dev_config(37373, stubs=False, peer=peer)
    base = paths.WEB / folder
    assert config.name == name
    assert (config.data_dir, config.backup_dir, config.mail_dir, config.socket_path) == (
        base / "data",
        base / "backups",
        base / "mail",
        base / "run" / "sock",
    )


def test_dev_mode_refuses_root_the_image_and_an_installed_servers_data_saying_which(
    tmp_path, monkeypatch
):
    """S17.7: dev mode, with its seed users' fixed password, never runs as root, from the image
    or on an installed server's data; the refusal says which, after "refusing to start: "."""
    import os

    def refusal(config: Config) -> str:
        with pytest.raises(RefuseStart) as refused:
            main.refuse_dev(config)
        return str(refused.value)

    installed = main.dev_config(37373, False, False, Path("/var/lib/moolakata/dev"))
    assert refusal(installed) == "dev mode does not run on an installed server's data directory"
    ours = main.dev_config(37373, stubs=False, peer=False, base=tmp_path)
    with monkeypatch.context() as m:
        m.setattr(paths, "WEB", tmp_path)  # no dev.sh: the image
        assert refusal(ours) == (
            "dev mode runs only from a checkout of the repository, not the image"
        )
    monkeypatch.setattr(os, "geteuid", lambda: 0)
    assert refusal(ours) == "dev mode does not run as root"


@pytest.fixture
def started(monkeypatch):
    """What the server was started with: `runtime.start`, the running server, stood in for."""
    seen = []

    async def start(config, seed=False):
        seen.append((config, seed))
        return 0

    monkeypatch.setattr(runtime, "start", start)
    return seen


def test_only_a_dev_server_asked_to_plants_the_seed_users(tmp_path, started):
    """S17.7: the seed users and their fixed password are dev mode's, with `--seed`; an
    installed server (`moolakata serve`) never plants them."""
    toml = tmp_path / "moolakata.toml"
    toml.write_text(
        f'[server]\nname = "home"\nmode = "proxy"\n'
        f'[paths]\ndata = "{tmp_path}/d"\nbackups = "{tmp_path}/b"\n'
    )
    run = main.parser().parse_args
    assert main.cmd_serve(run(["--config", str(toml), "serve"])) == 0
    assert main.cmd_dev(run(["dev", "--data", str(tmp_path / "dev")])) == 0
    assert main.cmd_dev(run(["dev", "--data", str(tmp_path / "dev"), "--seed"])) == 0
    assert [(config.name, seed) for config, seed in started] == [
        ("home", False),
        ("dev", False),
        ("dev", True),
    ]
