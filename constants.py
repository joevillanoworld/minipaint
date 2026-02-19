"""
Constants for MiniPaint application.
Centralizes configuration values for easy maintenance.
"""

from PyQt5.QtGui import QColor

# Canvas settings
DEFAULT_CANVAS_WIDTH = 800
DEFAULT_CANVAS_HEIGHT = 600
BACKGROUND_COLOR = QColor(255, 255, 255)  # White

# Pen settings
DEFAULT_PEN_COLOR = QColor(0, 0, 0)  # Black
DEFAULT_PEN_WIDTH = 2
MIN_PEN_WIDTH = 1
MAX_PEN_WIDTH = 50

# Undo/Redo settings
MAX_UNDO_LEVELS = 50

# File settings
SUPPORTED_FORMATS = ['png']
DEFAULT_SAVE_FORMAT = 'PNG'
FILE_FILTER = "PNG Files (*.png)"

# Window settings
WINDOW_TITLE = "MiniPaint"
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 700
WINDOW_X = 100
WINDOW_Y = 100