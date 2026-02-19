User Manual and Documentation

1.1 Introduction
    Welcome to Minipaint, a simple and intuitive drawing application inspired by 
    classic MS Paint. This application allows you to create digital artwork using 
    various drawing tools, colors, and brush sizes.

1.2 Getting Started
    Launching the Application:
        Ensure Python 3.8+ and PyQt5 are installed on your system
        PyQt5 can be installed from Python’s standard package manager using:
        pip3 install PyQt5
    Navigate to the project directory in your terminal
    Run the command: python3 main.py
    The application window will open with a blank white canvas

    Understanding the Interface: 

    The application window consists of three main areas:
        Toolbar (top): Contains all drawing tools and controls
        Canvas (center): The white drawing area where you create your artwork
        Status Bar (bottom): Displays current tool, color, and pen width information

1.3 Using Drawing Tools
    Pencil Tool:
        Click the pencil icon
        Click and drag on the canvas to draw freehand lines
        Release the mouse button to complete the stroke

    Line Tool:
        Click the line icon
        Click to set the starting point
        Drag to see a preview of the line
        Release to draw the final line

    Eraser Tool:
        Click the eraser icon
        Click and drag to erase portions of your drawing
        The eraser replaces colored pixels with white background

1.4 Customizing Your Drawing
    Selecting Colors:
        Click the "Color" button in the toolbar
        Choose a color from the color picker dialog
        Click "OK" to apply the color

    Adjusting Pen Width:
        Locate the pen width slider in the toolbar
        Drag the slider
        The new width applies immediately to all drawing tools

1.5 Managing Your Work
    Clearing the Canvas:
        Click the "Clear" button to erase everything

    Undo/Redo:
        Click "Undo" to reverse the last action
        Click "Redo" to restore an undone action

    Saving Your Drawing:
        Click "File" then "Save"
        Choose a location and enter a filename
        The drawing will be saved as a PNG image file

    Loading a Drawing:
        Click "File" then "Open"
        Navigate to and select a PNG image file
        The image will be loaded onto the canvas
