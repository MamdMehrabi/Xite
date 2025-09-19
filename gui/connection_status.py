from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt6.QtCore import Qt

from .styles import GLOBAL_STYLE


class ConnectionStatusWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(GLOBAL_STYLE)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # Connection Status Label
        status_label = QLabel("Connection Status")
        status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Connect Button
        self.connect_button = QPushButton("قطع اتصال")
        self.connect_button.setObjectName("ConnectButton")
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.connect_button)
        button_layout.addStretch()

        # Status Text
        self.status_text = QLabel("متصل نیست")
        self.status_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(status_label)
        layout.addLayout(button_layout)
        layout.addWidget(self.status_text)

        self.setLayout(layout)

        # TODO: Add logic here to toggle connection state
        # Example: self.connect_button.clicked.connect(self.toggle_connection)

    # def toggle_connection(self):
    #     # Add connection logic here, e.g., connect/disconnect to XRay server
    #     pass
