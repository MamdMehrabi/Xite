from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout

from .connection_status import ConnectionStatusWidget
from .server_select import ServerSelectWidget
from .data_usage import DataUsageWidget
from .bottom_menu import BottomMenuWidget
from .styles import GLOBAL_STYLE


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Xite")
        self.setFixedSize(400, 600)  # Approximate size based on image
        self.setStyleSheet(GLOBAL_STYLE)

        # Central Widget with margin and rounded corners
        central_widget = QWidget()
        central_widget.setObjectName("MainFrame")
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)

        # Header with Logo
        header_label = QWidget()  # Placeholder for logo
        # TODO: Add actual icon: self.setWindowIcon(QIcon('path/to/icon.png'))

        # Assemble sections
        self.connection_status = ConnectionStatusWidget()
        self.server_select = ServerSelectWidget()
        self.data_usage = DataUsageWidget()
        self.bottom_menu = BottomMenuWidget()

        main_layout.addWidget(self.connection_status)
        main_layout.addWidget(self.server_select)
        main_layout.addWidget(self.data_usage)
        main_layout.addStretch()
        main_layout.addWidget(self.bottom_menu)

        central_widget.setLayout(main_layout)

        # TODO: Add overall app logic here, e.g., initialize XRay core
        # Example: import xray_module; self.xray = xray_module.init()
