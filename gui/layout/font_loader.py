"""Background loader for installed system font families.

Enumerating system fonts can stall the GUI thread on first access, so the
Layout tab pulls the family list off-thread via :class:`FontLoader` and caches
it for the rest of the process. The payload is plain strings, so handing the
result back to the GUI thread is safe.
"""
import atexit
import logging
from typing import List, Optional

from PySide6.QtCore import QThread, Signal

logger = logging.getLogger("imageai.layout.fonts")

# Process-wide cache: enumerate once, reuse for every widget that needs it.
_CACHE: Optional[List[str]] = None


def cached_families() -> Optional[List[str]]:
    """Return the cached family list, or ``None`` if it hasn't loaded yet."""
    return _CACHE


def _enumerate() -> List[str]:
    from PySide6.QtGui import QFontDatabase  # Qt6: fully static, query-safe off-thread
    families = [f for f in QFontDatabase.families() if f and not f.startswith((".", "@"))]
    return sorted(set(families), key=str.casefold)


class FontLoader(QThread):
    """Enumerate system font families off the GUI thread.

    Emits ``loaded(list_of_family_names)`` exactly once. On failure it logs and
    emits an empty list — font enumeration must never crash or hang the UI.
    """

    loaded = Signal(list)

    def run(self) -> None:  # noqa: D401 - QThread entry point
        global _CACHE
        try:
            families = _enumerate()
        except Exception as e:  # noqa: BLE001 - never let font loading take down the UI
            logger.error("System font enumeration failed: %s", e, exc_info=True)
            families = []
        if families:
            _CACHE = families
        self.loaded.emit(families)


# The one running loader, held here and never parented to a widget. A QThread
# parented to a widget is destroyed with it, and destroying a running QThread
# is fatal in Qt: the process aborts (Windows 0xC0000409). That happened when
# a ContentInspector was garbage-collected while fonts were still loading.
_LOADER: Optional[FontLoader] = None


def shared_loader() -> FontLoader:
    """Return the process-wide loader, starting it if no load is in progress.

    Connect to its ``loaded`` signal; Qt drops the connection when the
    receiving widget is destroyed, so widgets may come and go mid-load. A
    loader that finished without a result (empty list) is replaced, so a
    later caller retries the enumeration.
    """
    global _LOADER
    if _LOADER is None or (_LOADER.isFinished() and _CACHE is None):
        _LOADER = FontLoader()
        _LOADER.start()
    return _LOADER


# How long exit waits before it logs that it is still waiting.
_EXIT_WARN_MS = 10_000


def _wait_for_loader() -> None:
    """At interpreter exit, let a running load finish before Qt tears down.

    The wait has no deadline: giving up would leave a running QThread for Qt
    teardown to destroy, which aborts the process (the crash this module
    exists to prevent). Enumeration only reads the font database, so it ends.
    """
    if _LOADER is not None and _LOADER.isRunning():
        if not _LOADER.wait(_EXIT_WARN_MS):
            logger.warning("System font enumeration still running at exit; "
                           "waiting for it to finish")
            _LOADER.wait()


atexit.register(_wait_for_loader)
