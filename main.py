"""
MiniPaint - A simple drawing application.

Entry point for the application.
Creates QApplication and launches MainWindow.
"""

import sys
from PyQt5.QtWidgets import QApplication
from main_window import MainWindow


def main():
    """
    Application entry point.
    Creates and runs the Qt application.
    """
    # Create Qt application
    app = QApplication(sys.argv)
    
    # Create and show main window
    window = MainWindow()
    window.show()
    
    # Start event loop
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()