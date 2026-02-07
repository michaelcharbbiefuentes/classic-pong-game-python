"""
Pong Classic Game
=================

A classic Pong game built using Python and the Turtle graphics module.

This project was developed as a learning exercise to practice:
- Object-Oriented Programming (OOP)
- Event-driven programming (keyboard & mouse input)
- Game state management
- Modular project structure

The game features is for 2 player and has a custom-built UI, menu system, score tracking,
and increasing ball speed based on paddle collisions.

This project is part of my Python learning journey and demonstrates
the application of core programming concepts in a complete, playable game.
"""

from turtle import Screen
from background import Background
from ball import Ball
from controls import Controls
from paddle import Paddle
from wall import Wall
from game_logic import GameLogic
from game_ui import Game_UI

TOP_WALL_YCOR = 310
BOT_WALL_YCOR = -300
WALL_XCOR = 0
P1_X_COORDINATE = -420
P2_X_COORDINATE = 420
P1_COLOR = "red"
P2_COLOR = "blue"
Y_COORDINATE = 0


# Screen settings
screen = Screen()
screen.setup(900, 600)
screen.title("Pong Classic Game")
screen.bgcolor("light gray")
gif_path = "assets/logo.gif"
screen.addshape(gif_path)
screen.tracer(0)


# Initialized Object
background = Background(screen)
p1_paddle = Paddle(screen, (P1_X_COORDINATE, Y_COORDINATE), P1_COLOR)
p2_paddle = Paddle(screen, (P2_X_COORDINATE, Y_COORDINATE), P2_COLOR)
top_wall = Wall(screen, (WALL_XCOR, TOP_WALL_YCOR))
bot_wall = Wall(screen, (WALL_XCOR, BOT_WALL_YCOR))
game_ui = Game_UI(screen,background, P1_COLOR, P2_COLOR, p1_paddle, p2_paddle)
game_logic = GameLogic(screen,game_ui, top_wall, bot_wall, p1_paddle, p2_paddle, background)
ball = Ball(screen, game_logic)
game_logic.get_ball(ball)
game_ui.get_game_attributes(game_logic, ball)
controls = Controls(screen, p1_paddle, p2_paddle, game_logic, game_ui, background)
game_logic.get_controls(controls)
def main():
    screen.update()
    game_ui.logo_UI(gif_path)
    game_ui.show_main_menu()

    screen.update()


if __name__ == "__main__":
    main()

    screen.mainloop()