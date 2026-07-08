from PySide6.QtWidgets import (QStackedWidget, QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel)
from screens.home import HomeScreen
from screens.patch_browser import BrowserScreen
from screens.performance import PerformanceScreen

class WindowStack(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SATURN-7")
        self.resize(1024, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        self.stacked_widget = QStackedWidget()
        main_layout.addWidget(self.stacked_widget)

        self.home_screen = HomeScreen(self)
        self.browser_screen = BrowserScreen(self)
        self.performance_screen = PerformanceScreen(self)

        self.stacked_widget.addWidget(self.home_screen)
        self.stacked_widget.addWidget(self.browser_screen)
        self.stacked_widget.addWidget(self.performance_screen)

    def show_browser(self):
        self.stacked_widget.setCurrentWidget(self.browser_screen)

    def show_home(self):
        self.stacked_widget.setCurrentWidget(self.home_screen)

    def show_performance(self):
        self.stacked_widget.setCurrentWidget(self.performance_screen)
