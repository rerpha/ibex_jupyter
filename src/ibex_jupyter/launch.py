"""Start the scripting server, and publish its URL for the IBEX GUI.

The scripting server is a JupyterLab server. The GUI knows nothing about Jupyter: it shows the URL in
the connection file below, which is the whole contract between the two.

Run by the "IBEX Jupyter Server" scheduled task (as the windowless launch_jupyter.exe), or by hand with
`uv run python -m ibex_jupyter.launch`.
"""

import json
import os
import secrets
import sys
from pathlib import Path

PORT = 8899


def data_dir() -> Path:
    return Path(os.environ.get("LOCALAPPDATA") or Path.home() / ".local" / "share") / "IBEX"


def connection_file() -> Path:
    """The file the GUI reads: {"url": "<URL to show, including the login token>"}."""
    return data_dir() / "scripting_server.json"


def write_connection_file() -> str:
    """Write the connection file, with a new random token.

    Returns:
        The token.
    """
    file = connection_file()
    token = secrets.token_urlsafe(32)
    file.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps({"url": f"http://127.0.0.1:{PORT}/lab?token={token}"})
    # Only readable by this user (%LOCALAPPDATA% is per-user on Windows; the mode covers Linux)
    fd = os.open(file, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return token


def main() -> None:
    if sys.stderr is None:  # no console
        log = data_dir() / "jupyter_server.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        sys.stdout = sys.stderr = open(log, "a", buffering=1, encoding="utf-8")

    os.environ["JUPYTER_TOKEN"] = write_connection_file()

    # Only ever reachable from this machine, and on the port in the connection file. On the command line
    # because that overrides any config file, including one in the user's ~/.jupyter.
    sys.argv[1:1] = [
        f"--ServerApp.port={PORT}",
        "--ServerApp.ip=127.0.0.1",
        "--ServerApp.allow_remote_access=False",
        "--KernelManager.ip=127.0.0.1",
    ]

    from jupyterlab.labapp import main as lab_main

    sys.exit(lab_main())


if __name__ == "__main__":
    main()
