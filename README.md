# Karel - The Pygame

A simple, interactive 2D grid simulation inspired by the classic educational
tool "Karel the Robot." This project was built as a hands-on way to practice
Python, Object-Oriented Programming (OOP), and the Pygame library.

## Controls

Control Karel (the blue triangle) using your keyboard:

* `M`: Move forward one step in the current direction.
* `L`: Turn left (90 degrees).
* `P`: Pick up a beeper (red diamond) if you are standing on one.
* `D`: Drop a beeper (if you have at least one in your backpack).
* `ESC`: Quit the application.

##  Project Structure

The project is divided into four main modules to keep the code organized and
modular:

* `app.py`: The main game loop. Handles Pygame initialization, keyboard events,
  screen boundaries, and rendering.
* `karel.py`: Contains the `Karel` class. Manages the player's coordinates,
  orientation, backpack count, and draws the player shape.
* `beeper.py`: Contains the `Beeper` class. Handles the logic and drawing of
  the collectible items.
* `world.py`: Contains the `World` class. Responsible for drawing the 10x10
  background grid.

## Concepts Practiced

* **Object-Oriented Programming (OOP):** Encapsulating logic into distinct
  classes (`Karel`, `World`, `Beeper`).
* **Game Loop Mechanics:** Managing the Update-Render loop.
* **Event Handling:** Capturing and responding to user keyboard inputs.
* **2D Graphics:** Drawing polygons and grids using coordinates and math
  formulas.
