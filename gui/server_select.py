from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QComboBox, QHBoxLayout
from PyQt6.QtCore import Qt

from .styles import GLOBAL_STYLE


class ServerSelectWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(GLOBAL_STYLE)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)

        # Select Server Label
        select_label = QLabel("Select Server")
        select_label.setAlignment(Qt.AlignmentFlag.AlignLeft)

        # Server ComboBox
        self.server_combo = QComboBox()
        self.server_combo.setObjectName("ServerSelect")


        # Add sample servers; in real app, populate from config
        self.server_combo.addItem("مکان - ایران")
        self.server_combo.addItem("مکان - ایالات متحده")
        self.server_combo.addItem("مکان - آلمان")

        # Status and Ping
        status_ping_layout = QHBoxLayout()
        self.disconnected_label = QLabel("Disconnected")
        self.ping_label = QLabel("Ping: 45ms")
        status_ping_layout.addWidget(self.disconnected_label)
        status_ping_layout.addStretch()
        status_ping_layout.addWidget(self.ping_label)

        layout.addWidget(select_label)
        layout.addWidget(self.server_combo)
        layout.addLayout(status_ping_layout)

        self.setLayout(layout)

        # TODO: Add logic here for server selection
        # Example: self.server_combo.currentIndexChanged.connect(self.change_server)

    # def change_server(self, index):
    #     # Add XRay server switching logic here
    #     pass
