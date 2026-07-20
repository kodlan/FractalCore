"""Headless smoke test for the main window.

We run Qt without a display by forcing the ``offscreen`` platform plugin.
This lets the test build real Qt widgets in CI or a plain terminal, verifying
the GUI wiring works without opening a window.
"""

import os

# Must be set before QApplication is created / any Qt GUI import triggers a
# platform plugin. "offscreen" renders to memory instead of a real display.
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication  # noqa: E402

from fractalcore.gui.main_window import MainWindow  # noqa: E402


def test_main_window_builds() -> None:
    """The main window constructs with the expected title and a central widget."""
    # A single QApplication instance is required before creating widgets.
    app = QApplication.instance() or QApplication([])

    window = MainWindow()

    assert window.windowTitle() == "FractalCore"
    assert window.centralWidget() is not None

    # Keep a reference so it isn't garbage-collected mid-test.
    del app
