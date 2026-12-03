"""The reader's worker (requirements S9.8.4.2), at its edges: what its lock down lets it read.
The lock down itself is the kernel's, so it is stood in for here, as `test_reader_worker.py`
does: what is asked of it is the rule."""

import sys
from pathlib import Path

from moolakata.receipts import worker


def test_the_lock_down_reads_the_systems_folders_and_pythons_never_the_current_one(
    monkeypatch, tmp_path
):
    """S9.8.4.2: the worker reads the system's folders and Python's own, those of its path that
    are there; never an empty entry on the path (the folder it was started in) nor one not
    there."""
    from moolakata import sandbox

    asked = {}
    monkeypatch.setattr(sandbox, "not_dumpable", lambda: True)
    monkeypatch.setattr(sandbox, "no_network", lambda: True)

    def read_only(roots, writable, refuse):
        asked["roots"] = roots
        return True

    monkeypatch.setattr(sandbox, "read_only", read_only)
    there = tmp_path / "site-packages"
    there.mkdir()
    monkeypatch.setattr(sys, "path", ["", str(there), str(tmp_path / "gone")])
    worker._lock_down(tmp_path / "data")
    system = {Path(p) for p in ("/usr", "/lib", "/lib64", "/bin", "/etc", "/proc", "/sys")}
    python = {Path(p) for p in (sys.prefix, sys.base_prefix, sys.exec_prefix)}
    assert set(asked["roots"]) == system | python | {there}
