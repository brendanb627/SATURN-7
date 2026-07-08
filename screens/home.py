from PySide6.QtWidgets import QWidget, QPushButton, QVBoxLayout 

class HomeScreen(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app

        layout = QVBoxLayout(self)

        new_patch = QPushButton("NEW PATCH")

        layout.addWidget(new_patch)

        new_patch.clicked.connect(self.new_patch)

    def new_patch(self):
        self.app.show_browser()