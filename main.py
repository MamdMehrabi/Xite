import sys
import os

from PyQt6.QtWidgets import QApplication

from gui.main_window import MainWindow


if __name__ == "__main__":
    app = QApplication(sys.argv)

    plugin_path = '/usr/lib/qt6/plugins'
    if os.path.isdir(plugin_path):
        app.addLibraryPath(plugin_path)

    app.setStyle("Breeze")
    app.setPalette(app.style().standardPalette())
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
