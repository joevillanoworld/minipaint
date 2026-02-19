"""
Canvas widget for MiniPaint.
Handles drawing surface, mouse events, and rendering.
"""

from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QPixmap, QPainter
from constants import (
    DEFAULT_CANVAS_WIDTH,
    DEFAULT_CANVAS_HEIGHT,
    BACKGROUND_COLOR
)


class Canvas(QWidget):
    """
    Drawing canvas widget.
    Displays the pixmap buffer and captures mouse events for drawing.
    """

    def __init__(self, tool_manager):
        """
        Initialize canvas with tool manager reference.
        
        Args:
            tool_manager: ToolManager instance for accessing tools and settings
        """
        super().__init__()
        
        self.tool_manager = tool_manager
        
        # Canvas dimensions
        self.DEFAULT_WIDTH = DEFAULT_CANVAS_WIDTH
        self.DEFAULT_HEIGHT = DEFAULT_CANVAS_HEIGHT
        self.BACKGROUND_COLOR = BACKGROUND_COLOR
        
        # Drawing state
        self.is_drawing = False
        self.last_point = None
        
        # Pixmap buffers
        self.pixmap = None
        self.temp_pixmap = None
        
        self.initCanvas()

    def initCanvas(self):
        """Set up the canvas widget and pixmap buffer."""
        # Set widget size
        self.setFixedSize(self.DEFAULT_WIDTH, self.DEFAULT_HEIGHT)
        
        # Create main drawing buffer
        self.pixmap = QPixmap(self.DEFAULT_WIDTH, self.DEFAULT_HEIGHT)
        self.pixmap.fill(self.BACKGROUND_COLOR)
        
        # Enable mouse tracking
        self.setMouseTracking(True)

    def paintEvent(self, event):
        """
        Qt paint event - renders pixmap to widget.
        Called automatically when update() is called.
        
        Args:
            event: QPaintEvent (provided by Qt)
        """
        painter = QPainter(self)
        
        # Draw temp pixmap if it exists (for previews), otherwise main pixmap
        if self.temp_pixmap is not None:
            painter.drawPixmap(0, 0, self.temp_pixmap)
        else:
            painter.drawPixmap(0, 0, self.pixmap)

    def mousePressEvent(self, event):
        """
        Qt mouse press event handler.
        
        Args:
            event: QMouseEvent (provided by Qt)
        """
        if event.button() == Qt.LeftButton:
            self.is_drawing = True
            point = event.pos()
            
            # Validate point is within canvas bounds
            if not self._isPointInBounds(point):
                return
            
            self.last_point = point
            
            # Delegate to current tool
            current_tool = self.tool_manager.getCurrentTool()
            current_tool.onPress(self, point)

    def mouseMoveEvent(self, event):
        """
        Qt mouse move event handler.
        
        Args:
            event: QMouseEvent (provided by Qt)
        """
        if self.is_drawing:
            point = event.pos()
            
            # Clamp point to canvas bounds
            point = self._clampPoint(point)
            
            # Delegate to current tool
            current_tool = self.tool_manager.getCurrentTool()
            current_tool.onMove(self, point)
            
            self.last_point = point

    def mouseReleaseEvent(self, event):
        """
        Qt mouse release event handler.
        
        Args:
            event: QMouseEvent (provided by Qt)
        """
        if event.button() == Qt.LeftButton and self.is_drawing:
            point = event.pos()
            
            # Clamp point to canvas bounds
            point = self._clampPoint(point)
            
            # Delegate to current tool
            current_tool = self.tool_manager.getCurrentTool()
            current_tool.onRelease(self, point)
            
            self.is_drawing = False
            self.last_point = None

    def _isPointInBounds(self, point: QPoint) -> bool:
        """
        Check if point is within canvas bounds.
        
        Args:
            point: QPoint to check
            
        Returns:
            True if point is within bounds
        """
        return (0 <= point.x() < self.DEFAULT_WIDTH and
                0 <= point.y() < self.DEFAULT_HEIGHT)

    def _clampPoint(self, point: QPoint) -> QPoint:
        """
        Clamp point to canvas bounds.
        
        Args:
            point: QPoint to clamp
            
        Returns:
            Clamped QPoint
        """
        x = max(0, min(point.x(), self.DEFAULT_WIDTH - 1))
        y = max(0, min(point.y(), self.DEFAULT_HEIGHT - 1))
        return QPoint(x, y)

    def getPixmap(self) -> QPixmap:
        """
        Get the current canvas pixmap.
        
        Returns:
            Current QPixmap
        """
        return self.pixmap

    def setPixmap(self, pixmap: QPixmap):
        """
        Set canvas to display given pixmap.
        
        Args:
            pixmap: QPixmap to display
        """
        if pixmap is None or pixmap.isNull():
            print("Error: Invalid pixmap")
            return
        
        # Resize if necessary
        if (pixmap.width() != self.DEFAULT_WIDTH or
            pixmap.height() != self.DEFAULT_HEIGHT):
            pixmap = pixmap.scaled(
                self.DEFAULT_WIDTH,
                self.DEFAULT_HEIGHT,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        
        self.pixmap = pixmap
        self.temp_pixmap = None
        self.update()

    def clearCanvas(self):
        """Clear the entire canvas to background color."""
        self.pixmap.fill(self.BACKGROUND_COLOR)
        self.temp_pixmap = None
        self.update()

    def saveState(self) -> QPixmap:
        """
        Save current canvas state.
        
        Returns:
            Copy of current pixmap
        """
        return self.pixmap.copy()

    def restoreState(self, pixmap: QPixmap):
        """
        Restore canvas to given state.
        
        Args:
            pixmap: QPixmap state to restore
        """
        if pixmap is None or pixmap.isNull():
            print("Error: Invalid pixmap for restore")
            return
        
        self.pixmap = pixmap.copy()
        self.temp_pixmap = None
        self.update()