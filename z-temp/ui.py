import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtGui import QPainter, QColor
from PySide6.QtCore import QTimer, Qt

class CRTOverlay(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Animation variables
        self.offset = 0

        # Timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(16)

        

    def animate(self):

        self.offset += 1

        if self.offset > 3:
            self.offset = 0

        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setPen(QColor(255,255,255,20))

        for y in range(-3, self.height(), 3):
            painter.drawLine(
                0,
                y + self.offset,
                self.width(),
                y + self.offset
            )

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SATURN-7")
        self.setGeometry(100, 100, 1024, 600)
        self.overlay = CRTOverlay(self)
        self.overlay.setGeometry(self.rect())
        self.overlay.raise_()
        self.overlay.show()

        # 1. Create a central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        content = QWidget()
        content.setGeometry(100, 100, 800, 400)

        # 2. Create and set the layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # 3. Add a label to the layout
        label = QLabel("SATURN-7")
        label.setStyleSheet("color: red; font-size: 48px; font-weight: bold;")
        # 4. Add a button to the layout
        newButton = QPushButton("NEW PATCH")
        newButton.setStyleSheet("""
            QPushButton{
                background:#222;
                color:white;
                border: 3px solid #555;
                font-size: 30px;
                padding: 20px;
            }

            QPushButton:hover{
                background:#444;
            }

            QPushButton:pressed{
                background:#666;
            }
            """)

        favButton = QPushButton("FAVORITES")
        favButton.setStyleSheet("""
            QPushButton{
                background:#222;
                color:white;
                border: 3px solid #555;
                font-size: 30px;
                margin: 20px;
                padding: 20px;
            }

            QPushButton:hover{
                background:#444;
            }

            QPushButton:pressed{
                background:#666;
            }
            """)

        setsButton = QPushButton("LIVE SETS")
        setsButton.setStyleSheet("""
            QPushButton{
                background:#222;
                color:white;
                border: 3px solid #555;
                font-size: 30px;
                padding: 20px;
                
            }

            QPushButton:hover{
                background:#444;
            }

            QPushButton:pressed{
                background:#666;
            }
            """)
        
        # Note: layout.addWidget() replaces the need for .setGeometry() and .show()
        layout.addWidget(label)
        layout.addWidget(newButton)
        layout.addWidget(favButton)
        layout.addWidget(setsButton)
        

        # layout.addStretch(1)
        layout.setContentsMargins(250, 100, 250, 150)

        
        setsButton.clicked.connect(self.on_button_click)

    def on_button_click(self):
        print("Button clicked!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    window.overlay.raise_()
    
    sys.exit(app.exec())
