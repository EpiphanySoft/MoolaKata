"""The `moolakata` command line: what each command runs, and what `--help` tells the host's
operator (the image's health check, S13.6; dev mode, S17.7)."""

import pytest

from moolakata import main
from moolakata.config import CONFIG_ENV, DEFAULT_CONFIG


def shown(capsys, monkeypatch, *argv: str) -> str:
    """`moolakata <argv> --help` as one line, however it wraps, and plain wherever it runs."""
    monkeypatch.setenv("NO_COLOR", "1")
    with pytest.raises(SystemExit) as done:
        main.parser().parse_args([*argv, "--help"])
    assert done.value.code == 0
    return " ".join(capsys.readouterr().out.split())


def test_each_command_runs_its_own_work():
    """`moolakata health` is the image's health check (S13.6, the Dockerfile's HEALTHCHECK);
    `serve`, `dev` and `openapi` each run theirs."""
    run = {
        "serve": main.cmd_serve,
        "dev": main.cmd_dev,
        "health": main.cmd_health,
        "openapi": main.cmd_openapi,
    }
    for name, func in run.items():
        args = main.parser().parse_args([name])
        assert (args.command, args.func) == (name, func)


def test_moolakata_help_names_itself_and_lists_its_commands_and_options(capsys, monkeypatch):
    """The operator learns the commands from `moolakata --help`: it is called `moolakata`
    however it was started (here, by pytest), and each command and option says what it is."""
    text = shown(capsys, monkeypatch)
    assert text.startswith("usage: moolakata [-h] [--config CONFIG] [-v] {serve,dev,health,")
    for line in (
        " MoolaKata server ",
        " serve run the server (the default) ",
        " dev run the server from a checkout, for development ",
        " health check that the running server answers ",
        " openapi print the API's OpenAPI document ",
        f" --config CONFIG the config file (default: the TOML in {CONFIG_ENV}, else "
        f"{DEFAULT_CONFIG}) ",
    ):
        assert line in text, line
    assert text.endswith(" -v, --verbose")


def test_moolakata_dev_help_says_what_each_option_takes_and_does(capsys, monkeypatch):
    """S17.7: `moolakata dev --help` names what each option takes and says what it does."""
    text = shown(capsys, monkeypatch, "dev")
    assert text.startswith(
        "usage: moolakata dev [-h] [--seed] [--stubs] [--peer] [--port PORT] [--data DATA] "
        "[--listen ADDR] [--hostname NAME] [--frozen WHEN] "
    )
    for line in (
        " --seed seed users and a year of data ",
        " --stubs use the stub price source ",
        " --peer a second server, for links ",
        " --port PORT --data ",
        " --data DATA where dev mode keeps its data (default web/.dev) ",
        " --listen ADDR the address to listen on (default 127.0.0.1; 0.0.0.0 for every interface) ",
        " --hostname NAME a name or address the certificate also covers, such as "
        "moolakata.loco (repeatable) ",
    ):
        assert line in text, line
    assert text.endswith(
        " --frozen WHEN a fixed clock and repeatable ids, for the generated mockup (an ISO time "
        "with zone)"
    )
