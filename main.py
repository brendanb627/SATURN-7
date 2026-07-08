import sys
from PySide6.QtWidgets import QApplication
from app import WindowStack


if __name__ == "__main__":
    app = QApplication(sys.argv)
    windowStack = WindowStack()
    windowStack.show()
    sys.exit(app.exec())