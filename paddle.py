from turtle import Turtle

Y_COORDINATE = 20
STEP = 20
PADDLE_HEIGHT = 40
PLAY_AREA_MAX_YCOR = 280 - PADDLE_HEIGHT
PLAY_AREA_MIN_YCOR = -280 + PADDLE_HEIGHT


class Paddle(Turtle):
    def __init__(self, screen, coordinates, color):
        super().__init__()
        self.screen = screen
        self.shape("square")
        self.shapesize(4, 1)
        self.hideturtle()
        self.color(color)
        self.penup()
        self.setpos(coordinates)



    def move_paddle_up(self):
        if PLAY_AREA_MAX_YCOR >= self.ycor():
            new_ycor = self.ycor() + STEP
            self.goto(self.xcor(), new_ycor)
            self.screen.update()


    def move_paddle_down(self):
        if PLAY_AREA_MIN_YCOR <= self.ycor():
            new_ycor = self.ycor() - STEP
            self.goto(self.xcor(), new_ycor)
            self.screen.update()


