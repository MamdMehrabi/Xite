from PyQt6.QtWidgets import QWidget, QHBoxLayout, QPushButton

from .styles import GLOBAL_STYLE


class BottomMenuWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(GLOBAL_STYLE)

        layout = QHBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(20)

        # Bottom buttons with emojis
        home_button = QPushButton("🏠")
        home_button.setObjectName("BottomButton")
        globe_button = QPushButton("🌍")
        globe_button.setObjectName("BottomButton")
        settings_button = QPushButton("⚙️")
        settings_button.setObjectName("BottomButton")

        layout.addStretch()
        layout.addWidget(home_button)
        layout.addWidget(globe_button)
        layout.addWidget(settings_button)
        layout.addStretch()

        self.setLayout(layout)

        # TODO: Add logic for button clicks
        # Example: home_button.clicked.connect(self.go_home)
        # def go_home(self):
        #     # Navigation logic here
        #     pass
