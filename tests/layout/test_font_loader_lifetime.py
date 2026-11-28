"""The system-font loader must outlive any widget that asked for it.

A FontLoader QThread used to be parented to its ContentInspector. When pytest
garbage-collected an inspector while fonts were still loading, Qt destroyed the
running thread and aborted the whole process (Windows 0xC0000409), which took
the rest of the test run with it. Against that old code,
``test_inspector_destroyed_mid_load_does_not_abort`` fails because no shared
loader exists; a loader that is shared but parented again would abort the
pytest process outright, which is also a failed run.
"""
import threading

import pytest

from gui.layout import font_loader


@pytest.fixture
def gated_fonts(monkeypatch):
    """A fresh loader state whose enumeration waits until the test releases it."""
    gate = threading.Event()
    result = {"families": ["Alpha", "Beta"]}

    def slow_enumerate():
        assert gate.wait(10), "test never released the font enumeration"
        return list(result["families"])

    monkeypatch.setattr(font_loader, "_CACHE", None)
    monkeypatch.setattr(font_loader, "_LOADER", None)
    monkeypatch.setattr(font_loader, "_enumerate", slow_enumerate)
    yield gate, result
    gate.set()
    loader = font_loader._LOADER
    if loader is not None:
        assert loader.wait(10_000)


def test_shared_loader_is_unparented_and_reused(qapp, gated_fonts):
    gate, _ = gated_fonts
    loader = font_loader.shared_loader()
    assert loader.parent() is None
    assert loader.isRunning()
    assert font_loader.shared_loader() is loader  # no second thread mid-load
    gate.set()
    assert loader.wait(10_000)
    assert font_loader.cached_families() == ["Alpha", "Beta"]
    assert font_loader.shared_loader() is loader  # loaded: nothing restarts


def test_empty_result_lets_a_later_caller_retry(qapp, gated_fonts):
    gate, result = gated_fonts
    result["families"] = []
    gate.set()
    first = font_loader.shared_loader()
    assert first.wait(10_000)
    assert font_loader.cached_families() is None
    result["families"] = ["Gamma"]
    second = font_loader.shared_loader()
    assert second is not first
    assert second.wait(10_000)
    assert font_loader.cached_families() == ["Gamma"]


def test_inspector_destroyed_mid_load_does_not_abort(qapp, gated_fonts):
    import shiboken6
    from gui.layout.content_inspector import ContentInspector

    gate, _ = gated_fonts
    insp = ContentInspector()
    loader = font_loader._LOADER
    assert loader is not None and loader.isRunning()
    shiboken6.delete(insp)          # destroy the C++ widget now, mid-load
    del insp
    gate.set()
    assert loader.wait(10_000)      # the thread finished on its own
    assert font_loader.cached_families() == ["Alpha", "Beta"]
