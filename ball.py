from turtle import Turtle
import random

BALL_X_COORDINATE = 0
BALL_Y_COORDINATE = 0
MOVE = 2

ANGLE = ["up", "down"]

class Ball(Turtle):
    def __init__(self, screen, gamelogic):
        super().__init__()
        self.screen = screen
        self.gamelogic = gamelogic
        self.shape("square")
        self.hideturtle()
        self.penup()
        self.color("black", "white")
        self.pensize(1)
        self.is_bounce = False
        self.ball_angle = random.choice(ANGLE)
        self.ball_direction = "left"
        self.ball_is_moving = True


    def ball_movement(self):
        self.timer = self.gamelogic.ball_speed

        while not self.ball_is_moving:
            self.hideturtle()
            return False
        if self.ball_angle == "down" and self.ball_direction == "right":
            new_x = self.xcor() + MOVE
            new_y = self.ycor() - MOVE
            self.goto(new_x, new_y)

        elif self.ball_angle == "up" and self.ball_direction == "right":
            new_x = self.xcor() + MOVE
            new_y = self.ycor() + MOVE
            self.goto(new_x, new_y)
        elif self.ball_angle == "down" and self.ball_direction == "left":
            new_x = self.xcor() - MOVE
            new_y = self.ycor() - MOVE
            self.goto(new_x, new_y)
        elif self.ball_angle == "up" and self.ball_direction == "left":
            new_x = self.xcor() - MOVE
            new_y = self.ycor() + MOVE
            self.goto(new_x, new_y)

        self.ball_angle = self.gamelogic.if_ball_hit_wall(self.ycor(), self.ball_angle)
        self.ball_direction = self.gamelogic.if_ball_hit_paddle(self.xcor(), self.ycor(), self.ball_direction)
        game_state = self.gamelogic.if_ball_not_catch(self.xcor())
        self.ball_is_moving = game_state
        self.screen.update()
        self.screen.ontimer(self.ball_movement, self.timer)

