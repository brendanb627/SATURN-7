from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class PerformanceScreen(QWidget):

    def __init__(self, app):
        super().__init__()

        self.app = app

        layout = QVBoxLayout(self)

        self.label = QLabel("Grand Piano")

        layout.addWidget(self.label)