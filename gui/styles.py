from PyQt6.QtGui import QColor, QLinearGradient, QGradient

# Define color constants
PRIMARY_COLOR = QColor(0, 128, 255)  # Blue-ish for accents
BACKGROUND_COLOR = QColor(20, 30, 50)  # Dark background
GRADIENT_START = QColor(0, 200, 200)  # Teal start
GRADIENT_END = QColor(0, 128, 128)  # Darker teal end
BUTTON_ORANGE = QColor(255, 165, 0)  # Orange for connect button
TEXT_COLOR = QColor(255, 255, 255)  # White text
SECONDARY_TEXT_COLOR = QColor(200, 200, 200)  # Light gray

# Function to create a linear gradient for backgrounds
def create_gradient(widget_height):
    gradient = QLinearGradient(0, 0, 0, widget_height)
    gradient.setSpread(QGradient.Spread.PadSpread)
    gradient.setColorAt(0, GRADIENT_START)
    gradient.setColorAt(1, GRADIENT_END)
    return gradient


# Global style sheet for the application
GLOBAL_STYLE = """
QMainWindow {
    background-color: #142032;  /* Dark blue background */
}

QWidget#MainFrame {
    background-color: #1e2a3c;  /* Slightly lighter dark */
    border-radius: 20px;
    margin: 20px;
}

QLabel {
    color: white;
    font-size: 14px;
    font-weight: bold;
}

QPushButton#ConnectButton {
    background-color: orange;
    border-radius: 50px;
    color: white;
    font-size: 18px;
    padding: 10px;
    min-width: 100px;
    min-height: 100px;
}

QPushButton#ConnectButton:hover {
    background-color: darkorange;
}

QComboBox#ServerSelect {
    background-color: #2c3e50;
    border-radius: 10px;
    color: white;
    padding: 10px;
}

QWidget#DataUsageGraph {
    background-color: #2c3e50;
    border-radius: 10px;
}

QPushButton#BottomButton {
    background: transparent;
    border: none;
    font-size: 24px;  /* For emojis */
}
"""
