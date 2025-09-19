from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout
from PyQt6.QtGui import QPainter, QPen, QBrush, QLinearGradient, QColor
from PyQt6.QtCore import Qt, QPoint, QTimer

from .styles import GLOBAL_STYLE


class DataUsageWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(GLOBAL_STYLE)
        self.setObjectName("DataUsageGraph")
        self.setFixedHeight(120)  # Increased height for better visuals

        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)  # Increased margins for elegance
        layout.setSpacing(10)

        usage_label = QLabel("مصرف داده")
        usage_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        usage_label.setStyleSheet("font-size: 16px; color: #e0e0e0; text-shadow: 0 0 5px #00ffff;")

        # Graph Placeholder - Enhanced with smooth curve
        self.graph_widget = QWidget()
        self.graph_widget.setFixedHeight(70)
        self.graph_widget.setStyleSheet(
            "background-color: rgba(44, 62, 80, 0.9); border-radius: 15px; border: 1px solid #00ccff;"
        )

        # Stats with animated updates
        stats_layout = QHBoxLayout()
        self.upload_label = QLabel("Upload: 12.5 MB/s")
        self.download_label = QLabel("دانلود: 2.1 MB/s")
        self.upload_label.setStyleSheet("font-size: 12px; color: #a0e0a0;")
        self.download_label.setStyleSheet("font-size: 12px; color: #a0e0a0;")
        stats_layout.addWidget(self.upload_label)
        stats_layout.addStretch()
        stats_layout.addWidget(self.download_label)

        layout.addWidget(usage_label)
        layout.addWidget(self.graph_widget)
        layout.addLayout(stats_layout)

        self.setLayout(layout)

        # Simulate data updates with a timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_data)
        self.timer.start(2000)  # Update every 2 seconds

        self.upload_value = 12.5
        self.download_value = 2.1

    def update_data(self):
        # Simulate dynamic data changes
        self.upload_value += 0.1 if self.upload_value < 15 else -0.1
        self.download_value += 0.05 if self.download_value < 3 else -0.05
        self.upload_label.setText(f"Upload: {self.upload_value:.1f} MB/s")
        self.download_label.setText(f"دانلود: {self.download_value:.1f} MB/s")
        self.graph_widget.repaint()

    def paintEvent(self, event):
        painter = QPainter(self.graph_widget)
        if not painter.isActive():
            painter.begin(self.graph_widget)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Enhanced gradient with a shimmer effect
        gradient = QLinearGradient(0, 0, 0, self.graph_widget.height())
        gradient.setColorAt(0, QColor(0, 200, 200, 150))  # Semi-transparent teal
        gradient.setColorAt(0.5, QColor(0, 128, 128, 200))
        gradient.setColorAt(1, QColor(0, 80, 80, 150))
        painter.fillRect(self.graph_widget.rect(), QBrush(gradient))

        # Draw a smooth curve graph
        pen = QPen(QColor(100, 255, 100, 200), 3, Qt.PenStyle.SolidLine)  # Green with transparency
        painter.setPen(pen)
        width = self.graph_widget.width()
        height = self.graph_widget.height()
        points = [
            QPoint(0, height - 10),
            QPoint(int(width * 0.2), height - 20),
            QPoint(int(width * 0.4), height - 30),
            QPoint(int(width * 0.6), height - 25),
            QPoint(int(width), height - 35)
        ]
        painter.drawPolyline(*points)

        # Add a subtle grid for depth
        pen = QPen(QColor(0, 255, 255, 50), 1, Qt.PenStyle.DotLine)
        painter.setPen(pen)
        for y in range(0, height, 10):
            painter.drawLine(0, y, width, y)

        painter.end()

        # TODO: Add real data usage logic here, e.g., fetch from XRay and update points dynamically
        # Example: Update points based on real upload/download rates
