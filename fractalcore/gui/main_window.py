"""The application's main window.

This is intentionally minimal: it opens a window with a placeholder so we can
verify the GUI stack (PySide6/Qt) runs end-to-end before any fractal
computation or rendering code exists.

Per the project architecture, the GUI layer must not contain fractal
computation logic. This module only builds and arranges widgets.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QMainWindow


class MainWindow(QMainWindow):
    """The top-level application window.

    For now it shows a single centered placeholder label. Real content (the
    rendered fractal viewport, catalog, and parameter panels) is added in
    later steps.
    """

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("FractalCore")
        self.resize(800, 600)

        placeholder = QLabel("FractalCore — GUI is running")
        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(placeholder)

        self.statusBar().showMessage("Ready")