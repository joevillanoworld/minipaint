"""
Main window for MiniPaint application.
Contains menu bar, toolbar, and canvas.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QToolBar, QAction,
    QColorDialog, QSlider, QLabel, QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QPixmap
from canvas import Canvas
from tool_manager import ToolManager
from constants import (
    WINDOW_TITLE,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_X,
    WINDOW_Y,
    FILE_FILTER
)


class MainWindow(QMainWindow):
    """
    Main application window.
    Acts as controller connecting UI elements to application logic.
    """

    def __init__(self):
        """Initialize main window and all UI components."""
        super().__init__()
        
        # Create tool manager
        self.tool_manager = ToolManager()
        
        # Create canvas
        self.canvas = Canvas(self.tool_manager)
        
        # Track current file
        self.current_file = None
        
        # Set up UI
        self.initUI()
        self.createMenuBar()
        self.createToolbar()

    def initUI(self):
        """Set up the main window."""
        self.setWindowTitle(WINDOW_TITLE)
        self.setGeometry(WINDOW_X, WINDOW_Y, WINDOW_WIDTH, WINDOW_HEIGHT)
        
        # Create central widget with layout
        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
        
        # Create status bar
        self.statusBar().showMessage("Ready")

    def createMenuBar(self):
        """Create the menu bar with File menu."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        # Open action
        open_action = QAction("&Open", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.onOpen)
        file_menu.addAction(open_action)
        
        # Save action
        save_action = QAction("&Save", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.onSave)
        file_menu.addAction(save_action)
        
        file_menu.addSeparator()
        
        # Clear action
        clear_action = QAction("&Clear Canvas", self)
        clear_action.setShortcut("Ctrl+Shift+C")
        clear_action.triggered.connect(self.onClear)
        file_menu.addAction(clear_action)
        
        file_menu.addSeparator()
        
        # Exit action
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

    def createToolbar(self):
        """Create the toolbar with tool buttons and controls."""
        toolbar = QToolBar()
        toolbar.setMovable(False)
        self.addToolBar(toolbar)
        
        # Pencil tool
        self.pencil_action = QAction("Pencil", self)
        self.pencil_action.setCheckable(True)
        self.pencil_action.setChecked(True)  # Default tool
        self.pencil_action.triggered.connect(lambda: self.onToolSelected('pencil'))
        toolbar.addAction(self.pencil_action)
        
        # Line tool
        self.line_action = QAction("Line", self)
        self.line_action.setCheckable(True)
        self.line_action.triggered.connect(lambda: self.onToolSelected('line'))
        toolbar.addAction(self.line_action)
        
        # Eraser tool
        self.eraser_action = QAction("Eraser", self)
        self.eraser_action.setCheckable(True)
        self.eraser_action.triggered.connect(lambda: self.onToolSelected('eraser'))
        toolbar.addAction(self.eraser_action)
        
        toolbar.addSeparator()
        
        # Color picker
        self.color_action = QAction("Color", self)
        self.color_action.triggered.connect(self.onColorPicked)
        toolbar.addAction(self.color_action)
        
        toolbar.addSeparator()
        
        # Pen width label
        toolbar.addWidget(QLabel("  Width:  "))
        
        # Pen width slider
        self.width_slider = QSlider(Qt.Horizontal)
        self.width_slider.setMinimum(1)
        self.width_slider.setMaximum(50)
        self.width_slider.setValue(2)
        self.width_slider.setFixedWidth(150)
        self.width_slider.valueChanged.connect(self.onPenWidthChanged)
        toolbar.addWidget(self.width_slider)
        
        # Width value label
        self.width_label = QLabel("2")
        self.width_label.setFixedWidth(30)
        toolbar.addWidget(self.width_label)
        
        toolbar.addSeparator()
        
        # Undo button
        self.undo_action = QAction("Undo", self)
        self.undo_action.setShortcut("Ctrl+Z")
        self.undo_action.setEnabled(False)
        self.undo_action.triggered.connect(self.onUndo)
        toolbar.addAction(self.undo_action)
        
        # Redo button
        self.redo_action = QAction("Redo", self)
        self.redo_action.setShortcut("Ctrl+Y")
        self.redo_action.setEnabled(False)
        self.redo_action.triggered.connect(self.onRedo)
        toolbar.addAction(self.redo_action)

    def onToolSelected(self, tool_name: str):
        """
        Handle tool selection from toolbar.
        
        Args:
            tool_name: Name of selected tool
        """
        # Uncheck all tool buttons
        self.pencil_action.setChecked(False)
        self.line_action.setChecked(False)
        self.eraser_action.setChecked(False)
        
        # Check the selected tool
        if tool_name == 'pencil':
            self.pencil_action.setChecked(True)
        elif tool_name == 'line':
            self.line_action.setChecked(True)
        elif tool_name == 'eraser':
            self.eraser_action.setChecked(True)
        
        # Update tool manager
        self.tool_manager.setTool(tool_name)
        
        # Update status bar
        self.statusBar().showMessage(f"Tool: {tool_name}")

    def onColorPicked(self):
        """Open color picker dialog and update pen color."""
        current_color = self.tool_manager.getPenColor()
        
        color = QColorDialog.getColor(current_color, self, "Select Color")
        
        if color.isValid():
            self.tool_manager.setPenColor(color)
            self.statusBar().showMessage(f"Color: {color.name()}")

    def onPenWidthChanged(self, value: int):
        """
        Handle pen width slider change.
        
        Args:
            value: New pen width value
        """
        self.tool_manager.setPenWidth(value)
        self.width_label.setText(str(value))
        self.statusBar().showMessage(f"Width: {value}")

    def onSave(self):
        """Save canvas to PNG file."""
        try:
            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Save Image",
                "",
                FILE_FILTER
            )
            
            if not filename:
                return  # User cancelled
            
            # Ensure .png extension
            if not filename.lower().endswith('.png'):
                filename += '.png'
            
            # Get pixmap and save
            pixmap = self.canvas.getPixmap()
            success = pixmap.save(filename, 'PNG')
            
            if success:
                self.current_file = filename
                self.statusBar().showMessage(f"Saved: {filename}")
                QMessageBox.information(self, "Success", "File saved successfully!")
            else:
                QMessageBox.warning(self, "Error", "Failed to save file.")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error saving file: {str(e)}")

    def onOpen(self):
        """Load PNG file onto canvas."""
        try:
            filename, _ = QFileDialog.getOpenFileName(
                self,
                "Open Image",
                "",
                FILE_FILTER
            )
            
            if not filename:
                return  # User cancelled
            
            # Check if file is PNG
            if not filename.lower().endswith('.png'):
                QMessageBox.warning(self, "Error", "File must be a PNG image.")
                return
            
            # Try to load the image
            loaded_pixmap = QPixmap()
            success = loaded_pixmap.load(filename)
            
            if not success:
                QMessageBox.warning(
                    self,
                    "Error",
                    "Failed to load image. File may be corrupted."
                )
                return
            
            # Warn if image is very large
            if loaded_pixmap.width() > 1920 or loaded_pixmap.height() > 1080:
                QMessageBox.warning(
                    self,
                    "Warning",
                    "Image is very large. May cause performance issues."
                )
            
            # Load was successful
            self.canvas.setPixmap(loaded_pixmap)
            self.tool_manager.clearHistory()
            
            self.current_file = filename
            self.statusBar().showMessage(f"Loaded: {filename}")
            self.updateUndoRedoButtons()
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error opening file: {str(e)}")

    def onClear(self):
        """Clear the canvas with confirmation."""
        reply = QMessageBox.question(
            self,
            "Clear Canvas",
            "Are you sure you want to clear the canvas? This cannot be undone.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            # Save current state for undo
            current_state = self.canvas.saveState()
            self.tool_manager.saveState(current_state)
            
            # Clear the canvas
            self.canvas.clearCanvas()
            
            # Update UI
            self.statusBar().showMessage("Canvas cleared")
            self.updateUndoRedoButtons()

    def onUndo(self):
        """Perform undo operation."""
        if self.tool_manager.canUndo():
            current_state = self.canvas.saveState()
            previous_state = self.tool_manager.undo(current_state)
            
            if previous_state is not None:
                self.canvas.restoreState(previous_state)
                self.statusBar().showMessage("Undo")
                self.updateUndoRedoButtons()

    def onRedo(self):
        """Perform redo operation."""
        if self.tool_manager.canRedo():
            next_state = self.tool_manager.redo()
            
            if next_state is not None:
                self.canvas.restoreState(next_state)
                self.statusBar().showMessage("Redo")
                self.updateUndoRedoButtons()

    def updateUndoRedoButtons(self):
        """Enable/disable undo and redo buttons based on stack state."""
        self.undo_action.setEnabled(self.tool_manager.canUndo())
        self.redo_action.setEnabled(self.tool_manager.canRedo())