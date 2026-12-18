"""Launcher for the "ibex" kernel: runs startup.py in the user namespace."""

import os
from pathlib import Path


def main() -> None:
    # Not ~/.ipython: the ipython_config.py that uktena left there also runs genie_startup
    os.environ.setdefault("IPYTHONDIR", str(Path.home() / ".ipython_ibex_jupyter"))
    # Channel access settings, as the GUI gave the PyDev console (from plugin_customization.ini)
    os.environ.setdefault("EPICS_CA_ADDR_LIST", "127.255.255.255 130.246.51.255 130.246.55.255 130.246.39.255 130.246.59.255 130.246.39.152:5066")
    os.environ.setdefault("EPICS_CA_AUTO_ADDR_LIST", "NO")
    os.environ.setdefault("EPICS_CA_MAX_ARRAY_BYTES", "150000000")

    from ipykernel.kernelapp import IPKernelApp
    from traitlets.config import Config

    c = Config()
    c.InteractiveShellApp.matplotlib = "widget"
    c.InteractiveShellApp.exec_files = [str(Path(__file__).with_name("startup.py"))]
    c.InteractiveShell.autocall = 0
    c.InteractiveShell.automagic = False
    IPKernelApp.launch_instance(config=c)


if __name__ == "__main__":
    main()
