"""
Drawing tools for MiniPaint.
Implements the Tool abstract base class and concrete tool implementations.
"""

from abc import ABC, abstractmethod
from PyQt5.QtCore import QPoint, Qt
from PyQt5.QtGui import QPainter, QPen, QColor
from PyQt5.QtCore import Qt
from constants import BACKGROUND_COLOR


class Tool(ABC):
    """
    Abstract base class for all drawing tools.
    Defines the interface that all tools must implement.
    """

    @abstractmethod
    def onPress(self, canvas, point: QPoint):
        """
        Called when mouse button is pressed.
        
        Args:
            canvas: Canvas instance
            point: QPoint where mouse was pressed
        """
        pass

    @abstractmethod
    def onMove(self, canvas, point: QPoint):
        """
        Called when mouse moves while button is pressed.
        
        Args:
            canvas: Canvas instance
            point: QPoint of current mouse position
        """
        pass

    @abstractmethod
    def onRelease(self, canvas, point: QPoint):
        """
        Called when mouse button is released.
        
        Args:
            canvas: Canvas instance
            point: QPoint where mouse was released
        """
        pass


class PencilTool(Tool):
    """
    Freehand drawing tool.
    Draws continuous lines following mouse movement.
    """

    def __init__(self):
        """Initialize pencil tool with no last point."""
        self.last_point = None

    def onPress(self, canvas, point: QPoint):
        """
        Start drawing at the pressed point.
        
        Args:
            canvas: Canvas instance
            point: Starting point
        """
        self.last_point = point
        
        # Draw a dot at the starting point
        painter = QPainter(canvas.pixmap)
        pen = QPen(
            canvas.tool_manager.getPenColor(),
            canvas.tool_manager.getPenWidth(),
            Qt.SolidLine,
            Qt.RoundCap,
            Qt.RoundJoin
        )
        painter.setPen(pen)
        painter.drawPoint(point)
        painter.end()
        
        canvas.update()

    def onMove(self, canvas, point: QPoint):
        """
        Draw line from last point to current point.
        
        Args:
            canvas: Canvas instance
            point: Current mouse position
        """
        if self.last_point is None:
            self.last_point = point
            return
        
        # Draw line from last point to current point
        painter = QPainter(canvas.pixmap)
        pen = QPen(
            canvas.tool_manager.getPenColor(),
            canvas.tool_manager.getPenWidth(),
            Qt.SolidLine,
            Qt.RoundCap,
            Qt.RoundJoin
        )
        painter.setPen(pen)
        painter.drawLine(self.last_point, point)
        painter.end()
        
        self.last_point = point
        canvas.update()

    def onRelease(self, canvas, point: QPoint):
        """
        Finish drawing and save state for undo.
        
        Args:
            canvas: Canvas instance
            point: Final mouse position
        """
        if self.last_point is not None:
            # Draw final segment
            painter = QPainter(canvas.pixmap)
            pen = QPen(
                canvas.tool_manager.getPenColor(),
                canvas.tool_manager.getPenWidth(),
                Qt.SolidLine,
                Qt.RoundCap,
                Qt.RoundJoin
            )
            painter.setPen(pen)
            painter.drawLine(self.last_point, point)
            painter.end()
            
            canvas.update()
        
        # Save state for undo
        current_state = canvas.saveState()
        canvas.tool_manager.saveState(current_state)
        
        # Reset
        self.last_point = None


class LineTool(Tool):
    """
    Straight line drawing tool.
    Draws a line from start point to end point with preview.
    """

    def __init__(self):
        """Initialize line tool with no start point."""
        self.start_point = None

    def onPress(self, canvas, point: QPoint):
        """
        Record the starting point of the line.
        
        Args:
            canvas: Canvas instance
            point: Starting point
        """
        self.start_point = point

    def onMove(self, canvas, point: QPoint):
        """
        Show preview of line from start to current point.
        
        Args:
            canvas: Canvas instance
            point: Current mouse position
        """
        if self.start_point is None:
            return
        
        # Create or reset temp pixmap for preview
        if canvas.temp_pixmap is None:
            canvas.temp_pixmap = canvas.pixmap.copy()
        else:
            canvas.temp_pixmap = canvas.pixmap.copy()
        
        # Draw preview line on temp pixmap
        painter = QPainter(canvas.temp_pixmap)
        pen = QPen(
            canvas.tool_manager.getPenColor(),
            canvas.tool_manager.getPenWidth(),
            Qt.SolidLine,
            Qt.RoundCap,
            Qt.RoundJoin
        )
        painter.setPen(pen)
        painter.drawLine(self.start_point, point)
        painter.end()
        
        canvas.update()

    def onRelease(self, canvas, point: QPoint):
        """
        Draw final line on main pixmap and save for undo.
        
        Args:
            canvas: Canvas instance
            point: End point of line
        """
        if self.start_point is None:
            return
        
        # Draw final line on main pixmap
        painter = QPainter(canvas.pixmap)
        pen = QPen(
            canvas.tool_manager.getPenColor(),
            canvas.tool_manager.getPenWidth(),
            Qt.SolidLine,
            Qt.RoundCap,
            Qt.RoundJoin
        )
        painter.setPen(pen)
        painter.drawLine(self.start_point, point)
        painter.end()
        
        # Clear temp pixmap
        canvas.temp_pixmap = None
        canvas.update()
        
        # Save state for undo
        current_state = canvas.saveState()
        canvas.tool_manager.saveState(current_state)
        
        # Reset
        self.start_point = None


class EraserTool(Tool):
    """
    Eraser tool.
    Erases by drawing white lines over existing content.
    """

    def __init__(self):
        """Initialize eraser tool with no last point."""
        self.last_point = None

    def onPress(self, canvas, point: QPoint):
        """
        Start erasing at the pressed point.
        
        Args:
            canvas: Canvas instance
            point: Starting point
        """
        self.last_point = point
        
        # Draw white dot at starting point
        painter = QPainter(canvas.pixmap)
        pen = QPen(
            BACKGROUND_COLOR,  # White
            canvas.tool_manager.getPenWidth(),
            Qt.SolidLine,
            Qt.RoundCap,
            Qt.RoundJoin
        )
        painter.setPen(pen)
        painter.drawPoint(point)
        painter.end()
        
        canvas.update()

    def onMove(self, canvas, point: QPoint):
        """
        Erase by drawing white line from last point to current point.
        
        Args:
            canvas: Canvas instance
            point: Current mouse position
        """
        if self.last_point is None:
            self.last_point = point
            return
        
        # Draw white line (erase)
        painter = QPainter(canvas.pixmap)
        pen = QPen(
            BACKGROUND_COLOR,  # White
            canvas.tool_manager.getPenWidth(),
            Qt.SolidLine,
            Qt.RoundCap,
            Qt.RoundJoin
        )
        painter.setPen(pen)
        painter.drawLine(self.last_point, point)
        painter.end()
        
        self.last_point = point
        canvas.update()

    def onRelease(self, canvas, point: QPoint):
        """
        Finish erasing and save state for undo.
        
        Args:
            canvas: Canvas instance
            point: Final mouse position
        """
        if self.last_point is not None:
            # Draw final erase segment
            painter = QPainter(canvas.pixmap)
            pen = QPen(
                BACKGROUND_COLOR,  # White
                canvas.tool_manager.getPenWidth(),
                Qt.SolidLine,
                Qt.RoundCap,
                Qt.RoundJoin
            )
            painter.setPen(pen)
            painter.drawLine(self.last_point, point)
            painter.end()
            
            canvas.update()
        
        # Save state for undo
        current_state = canvas.saveState()
        canvas.tool_manager.saveState(current_state)
        
        # Reset
        self.last_point = None