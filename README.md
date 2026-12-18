# ibex_jupyter

The Jupyter server behind the IBEX GUI's scripting perspective, as a uv project. It replaces uktena:
the IBEX GUI's script generator also uses this env's Python, and the GUI contains no Python of its own.

`uv sync` installs genie_python, ibex_bluesky_core and JupyterLab, plus all of the Jupyter config:
- `jupyter/config/jupyter_server_config.json`: port 8899 (the GUI's default) on localhost only, no terminals, and the `ibex` kernel as the only kernel.
  Jupyter's token authentication stays on; the GUI reads the token from the server's runtime file. `launch_jupyter` also forces
  localhost-only on the command line, which overrides any other config.
- `jupyter/config/labconfig/page_config.json`: turns off the JupyterLab features that open new browser windows
- `jupyter/data/kernels/ibex`: the kernel. It sets the channel access environment the PyDev console used to get from the GUI, then runs
  `src/ibex_jupyter/startup.py`. Plots are interactive (ipympl) and update while a scan is running.

## Developer machines

With [uv installed](https://isiscomputinggroup.github.io/ibex_developers_manual/system_components/python/Python-venvs.html#installing-uv):

```
git clone https://github.com/rerpha/ibex_jupyter C:\Instrument\Apps\jupyter
cd C:\Instrument\Apps\jupyter
uv sync
uv run jupyter lab
```

The GUI expects the env at `C:\Instrument\Apps\jupyter\.venv`, so the scripting perspective (when connected
to `localhost`) and the script generator both work with no setup. To use JupyterLab in a browser instead,
open the `http://127.0.0.1:8899/lab?token=...` URL that it prints.

To work on genie_python or ibex_bluesky_core, run `uv pip install -e <path to checkout>`; the next `uv sync`
undoes it.

## Instruments

The `jupyter_server` role in [ansible-playbooks](https://github.com/ISISComputingGroup/ansible-playbooks)
copies this repo to `C:\Instrument\Apps\jupyter` and runs `uv sync --frozen` there. It also creates the
"IBEX Jupyter Server" scheduled task, which runs `.venv\Scripts\launch_jupyter.exe` (no console window) at
logon. The server's log goes to `%LOCALAPPDATA%\IBEX\jupyter_server.log`.

## Per-instrument dependencies

Add a dependency group named after the instrument to `pyproject.toml`, then run `uv lock`:

```toml
[dependency-groups]
inst-larmor = ["some-package>=1.2"]
```

- Developers: `uv sync --group inst-larmor`
- Instruments: set `jupyter_server_groups: [inst-larmor]` in the instrument's host_vars in ansible-playbooks

Every group goes into the same `uv.lock`, so every instrument's packages are resolved together and reviewed
like any other change. If two instruments need incompatible versions, declare them in
[`[tool.uv] conflicts`](https://docs.astral.sh/uv/concepts/projects/config/#conflicting-dependencies).
Instrument scripts themselves stay in `C:\Instrument\Settings\config\NDX<inst>\Python`, as before.
