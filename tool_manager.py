"""
Tool manager for MiniPaint.
Manages current tool, drawing settings, and undo/redo functionality.
"""

from PyQt5.QtGui import QColor, QPixmap
from typing import List, Optional, Dict
from tools import Tool, PencilTool, LineTool, EraserTool
from constants import (
    DEFAULT_PEN_COLOR,
    DEFAULT_PEN_WIDTH,
    MIN_PEN_WIDTH,
    MAX_PEN_WIDTH,
    MAX_UNDO_LEVELS
)


class ToolManager:
    """
    Manages drawing tools, settings, and undo/redo history.
    Acts as central state manager for the application.
    """

    def __init__(self):
        """Initialize tool manager with default settings and tools."""
        # Current settings
        self.pen_color = DEFAULT_PEN_COLOR
        self.pen_width = DEFAULT_PEN_WIDTH
        
        # Undo/Redo stacks
        self.undo_stack: List[QPixmap] = []
        self.redo_stack: List[QPixmap] = []
        self.max_undo_levels = MAX_UNDO_LEVELS
        
        # Initialize tools
        self.tools: Dict[str, Tool] = {}
        self.current_tool: Optional[Tool] = None
        self.initializeTools()

    def initializeTools(self):
        """Create instances of all available tools."""
        self.tools['pencil'] = PencilTool()
        self.tools['line'] = LineTool()
        self.tools['eraser'] = EraserTool()
        
        # Set default tool
        self.current_tool = self.tools['pencil']

    def setTool(self, tool_name: str):
        """
        Switch to the specified tool.
        
        Args:
            tool_name: Name of tool ('pencil', 'line', 'eraser')
        """
        if tool_name not in self.tools:
            print(f"Error: Invalid tool name: {tool_name}")
            return
        
        self.current_tool = self.tools[tool_name]

    def getCurrentTool(self) -> Tool:
        """
        Get the currently active tool.
        
        Returns:
            Current Tool instance
        """
        return self.current_tool

    def setPenColor(self, color: QColor):
        """
        Set the drawing color.
        
        Args:
            color: QColor to use for drawing
        """
        if color is None or not color.isValid():
            print("Error: Invalid color")
            return
        
        self.pen_color = color

    def getPenColor(self) -> QColor:
        """
        Get the current drawing color.
        
        Returns:
            Current QColor
        """
        return self.pen_color

    def setPenWidth(self, width: int):
        """
        Set the pen width, clamping to valid range.
        
        Args:
            width: Pen width in pixels (will be clamped to MIN_PEN_WIDTH - MAX_PEN_WIDTH)
        """
        if width < MIN_PEN_WIDTH:
            width = MIN_PEN_WIDTH
        elif width > MAX_PEN_WIDTH:
            width = MAX_PEN_WIDTH
        
        self.pen_width = width

    def getPenWidth(self) -> int:
        """
        Get the current pen width.
        
        Returns:
            Current pen width in pixels
        """
        return self.pen_width

    def saveState(self, pixmap: QPixmap):
        """
        Save canvas state to undo stack.
        
        Args:
            pixmap: QPixmap representing current canvas state
        """
        # Create a copy to avoid reference issues
        pixmap_copy = pixmap.copy()
        
        # Add to undo stack
        self.undo_stack.append(pixmap_copy)
        
        # Limit stack size
        if len(self.undo_stack) > self.max_undo_levels:
            self.undo_stack.pop(0)
        
        # Clear redo stack (new action invalidates redo history)
        self.redo_stack.clear()

    def undo(self, current_pixmap: QPixmap) -> Optional[QPixmap]:
        """
        Undo the last operation.
        
        Args:
            current_pixmap: Current canvas state before undo
            
        Returns:
            Previous canvas state, or None if can't undo
        """
        if not self.undo_stack:
            return None
        
        # Save current state to redo stack
        current_copy = current_pixmap.copy()
        self.redo_stack.append(current_copy)
        
        # Get previous state from undo stack
        previous_state = self.undo_stack.pop()
        
        return previous_state

    def redo(self) -> Optional[QPixmap]:
        """
        Redo the last undone operation.
        
        Returns:
            Next canvas state, or None if can't redo
        """
        if not self.redo_stack:
            return None
        
        # Get next state from redo stack
        next_state = self.redo_stack.pop()
        
        # Add to undo stack
        self.undo_stack.append(next_state.copy())
        
        return next_state

    def canUndo(self) -> bool:
        """
        Check if undo is available.
        
        Returns:
            True if undo stack is not empty
        """
        return len(self.undo_stack) > 0

    def canRedo(self) -> bool:
        """
        Check if redo is available.
        
        Returns:
            True if redo stack is not empty
        """
        return len(self.redo_stack) > 0

    def clearHistory(self):
        """Clear both undo and redo stacks."""
        self.undo_stack.clear()
        self.redo_stack.clear()