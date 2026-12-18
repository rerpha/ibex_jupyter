# Kernel startup, from ibex_gui's (PyDev) Commands.java
import os

from genie_python.genie_startup import *  # noqa: F403 (calls set_instrument(None))

os.environ["FROM_IBEX"] = str(True)
os.environ.setdefault("MYPVPREFIX", prefix_pv_name(""))  # noqa: F405 (ibex_bluesky_core needs it)
from ibex_bluesky_core.run_engine import get_run_engine  # noqa: E402

RE = get_run_engine()

# ipympl's draw_idle waits for the browser to ask for the new image, which it can't while a cell is
# running, so live plots (e.g. LivePlot during a scan) would only update at the end. Send the image
# straight away instead: as a full frame, as the browser may not have had the previous one, and with
# syncing_data_url off, as until the browser has said hello ipympl would send a raw buffer, not a PNG.
from ipympl.backend_nbagg import Canvas as _Canvas  # noqa: E402


def _draw_idle(self, *args, **kwargs):
    self.syncing_data_url = False
    self._force_full = True
    self.draw()


_Canvas.draw_idle = _draw_idle
