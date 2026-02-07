# 🏓 Pong Classic Game (Python Turtle)

A classic **Pong game** built using **Python** and the **turtle graphics module**, featuring a custom UI, menus, score system, and modular game architecture.

This project was created as a learning exercise to practice in Python.

---

## 🎮 Features

- Two-player Pong gameplay (keyboard-controlled paddles)
- Custom-built UI (no default turtle forms)
- Main menu & retry menu
- Countdown before game start
- Score tracking and winner detection
- Increasing ball speed based on paddle hits
- Clean, modular project structure

---

## 🕹️ Controls

### Player 1 (Left Paddle)
- **W** → Move Up
- **S** → Move Down

### Player 2 (Right Paddle)
- **↑ Arrow** → Move Up
- **↓ Arrow** → Move Down

### Mouse
- Click **START GAME** to begin
- Click **PLAY AGAIN** after game over
- Click **QUIT** to exit

---

## 🏆 Game Rules

- First player to reach **5 points** wins the game
- Ball speed increases after multiple paddle bounces
- If the ball passes a paddle, the opposing player scores
- After a win, the retry menu is displayed

---

## 🧱 Project Structure

pong/
│
├── main.py # Entry point, screen setup, object wiring
├── game_logic.py # Core game rules, scoring, collision logic
├── game_ui.py # UI rendering, menus, countdown, score display
├── controls.py # Keyboard and mouse input handling
├── ball.py # Ball movement and physics
├── paddle.py # Paddle behavior and movement
├── wall.py # Top and bottom boundaries
├── background.py # Game backgrounds and decorations
├── assets/
│ └── logo.gif # Game logo


---

## 🚀 How to Run

### Requirements
- Python **3.8+**
- No external libraries required (uses built-in `turtle`)


🛠️ Concepts Practiced
- Object-Oriented Programming (OOP)
- Separation of Concerns
- Event-driven programming (onclick, onkeypress, ontimer)
- Game state management
- UI rendering with Turtle graphics

📌 Future Improvements
- Single-player mode with AI paddle
- Difficulty selection
- Sound effects
- Improved collision detection
- Refactoring game loop into a state machine
- Migration to pygame

👤 Author
Developed by Michael Charbbie Fuentes
This project is part of my Python learning journey and showcases my progress toward building interactive applications and games.

📜 License
This project is for educational purposes.
Feel free to fork, modify, and learn from it.

