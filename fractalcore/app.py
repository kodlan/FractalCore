"""Application entry point.

Creates the Qt application, shows the main window, and runs the event loop.
Kept deliberately thin: it wires things together but holds no GUI or
computation logic itself.

Run with:

    uv run python -m fractalcore.app
"""

import sys

from PySide6.QtWidgets import QApplication

from fractalcore.gui.main_window import MainWindow


def main() -> int:
    """Start the FractalCore GUI. Returns the Qt event loop's exit code."""
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())