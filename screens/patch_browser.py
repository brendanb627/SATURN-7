from PySide6.QtWidgets import QWidget, QPushButton, QVBoxLayout


class BrowserScreen(QWidget):

    def __init__(self, app):
        super().__init__()

        self.app = app

        layout = QVBoxLayout(self)

        back = QPushButton("Back")

        piano = QPushButton("Grand Piano")

        layout.addWidget(back)
        layout.addWidget(piano)

        back.clicked.connect(self.go_back)
        piano.clicked.connect(self.load_piano)

    def go_back(self):
        self.app.show_home()

    def load_piano(self):

        print("Loading Piano")

        self.app.show_performance()