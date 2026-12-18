"""Entry point for the "IBEX Jupyter Server" scheduled task (a windowless gui-script)."""

import os
import sys
from pathlib import Path


def main() -> None:
    # The GUI looks for jpserver-*.json here (JupyterServer.defaultRuntimeDir)
    if os.environ.get("APPDATA"):
        os.environ.setdefault("JUPYTER_RUNTIME_DIR", os.path.join(os.environ["APPDATA"], "jupyter", "runtime"))
    if sys.stderr is None:  # no console
        log = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "IBEX" / "jupyter_server.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        sys.stdout = sys.stderr = open(log, "a", buffering=1, encoding="utf-8")

    # Only ever reachable from this machine. On the command line because that overrides any config file,
    # including one in the user's ~/.jupyter.
    sys.argv[1:1] = ["--ServerApp.ip=127.0.0.1", "--ServerApp.allow_remote_access=False", "--KernelManager.ip=127.0.0.1"]

    from jupyterlab.labapp import main as lab_main

    sys.exit(lab_main())
