from turtle import Turtle

class Wall(Turtle):
    def __init__(self, screen, wall_coordinates):
        super().__init__()
        self.screen = screen
        self.shape("square")
        self.color("black")
        self.penup()
        self.shapesize(stretch_wid=1,stretch_len=50)
        self.setposition(wall_coordinates)
        self.screen.update()
