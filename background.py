from turtle import Turtle
GAP = 30
LINE_Y_COORDINATE = -285
class Background:
    def __init__(self, screen):
        self.screen = screen
        self.line = []

        self.game_winner_bg = Turtle()
        self.game_winner_bg.hideturtle()
        self.game_menu_bg = Turtle()
        self.game_menu_bg.hideturtle()

    def generate_mid_line(self):
        self.mid_line = Turtle()
        self.mid_line.hideturtle()
        self.mid_line.penup()
        self.mid_line.goto(0, LINE_Y_COORDINATE)
        self.mid_line.fillcolor("gray10")
        self.mid_line.setheading(90)
        for _ in range (0, 15):
            self.mid_line.begin_fill()
            for _ in range(2):
                self.mid_line.forward(20)
                self.mid_line.right(90)
                self.mid_line.forward(10)
                self.mid_line.right(90)
            self.mid_line.end_fill()
            self.mid_line.setheading(90)
            self.mid_line.forward(40)


    def generate_winner_bg(self):
        self.game_winner_bg.setpos(-160, 70 )
        self.game_winner_bg.pencolor("gray10")
        self.game_winner_bg.pensize(6)
        self.game_winner_bg.fillcolor("white")
        self.game_winner_bg.begin_fill()
        for _ in range(2):
            self.game_winner_bg.forward(320)
            self.game_winner_bg.right(90)
            self.game_winner_bg.forward(250)
            self.game_winner_bg.right(90)
        self.game_winner_bg.end_fill()
        self.game_winner_bg.penup()
        self.game_winner_bg.hideturtle()
        self.screen.update()

    def generate_menu_bg(self):
        self.game_menu_bg.penup()
        self.game_menu_bg.setpos(-180, -30)
        self.game_menu_bg.pendown()
        self.game_menu_bg.pencolor("gray10")
        self.game_menu_bg.pensize(6)

        self.game_menu_bg.fillcolor("white")
        self.game_menu_bg.begin_fill()
        for _ in range(2):
            self.game_menu_bg.forward(360)
            self.game_menu_bg.right(90)
            self.game_menu_bg.forward(200)
            self.game_menu_bg.right(90)
        self.game_menu_bg.end_fill()
        self.game_menu_bg.penup()
        self.game_menu_bg.hideturtle()
        self.screen.update()





