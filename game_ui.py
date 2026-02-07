from turtle import Turtle

P1_SCORE_X_COORDINATE = -100
P2_SCORE_X_COORDINATE = 80
SCORE_Y_COORDINATE = 200
QUIT_BUTTON_MAIN_1 = -160
QUIT_BUTTON_MAIN_2 = -174

TEXT_ALIGNMENT = "center"
SCORE_FONT_TEXT = ("Courier", 48, "bold")
GAME_WINNER_FONT_TEXT = ("Courier", 24, "bold")
WINNER_FONT_TEXT = ("Courier", 16, "bold")


# Button UI
BUTTON_FONT_TEXT = ("Courier", 18, "bold")



class Game_UI:
    def __init__(self, screen,background, p1_color, p2_color, p1_paddle, p2_paddle):
        self.screen = screen
        self.background = background
        self.p1_color = p1_color
        self.p2_color = p2_color
        self.p1_paddle = p1_paddle
        self.p2_paddle = p2_paddle
        self.game_winner_ui = Turtle("square")
        self.game_winner_ui.hideturtle()
        self.logo = Turtle()
        self.t = Turtle()
        self.t.hideturtle()
        self.game_logic = None
        self.ball = None

        self.is_play_button = False
        self.is_retry_button = False


    def get_game_attributes(self, game_logic, ball):
        self.game_logic = game_logic
        self.ball = ball

    def initialized_UI(self):
        self.background.generate_mid_line()
        self.p1_paddle.showturtle()
        self.p2_paddle.showturtle()
        self.ball.showturtle()
        self.player1_score_ui(self.game_logic.p1_score)
        self.player2_score_ui(self.game_logic.p2_score)

    def update_score(self):
        self.screen.update()
        self.p1_score_ui.clear()
        self.p2_score_ui.clear()
        self.screen.update()
        self.screen.update()
        self.player1_score_ui(self.game_logic.p1_score)
        self.player2_score_ui(self.game_logic.p2_score)


    def countdown(self,start_game):
        self.is_game_running = start_game
        self.t.hideturtle()
        self.t.setposition(0, 60)
        self.t.clear()
        self.initialized_UI()

        def timer(i):

            self.t.clear()
            if i == 0:
                self.t.color("green")
                self.t.write("GAME START", align="center", font=("Arial", 56, "bold"))
                self.screen.ontimer(lambda: self.game_logic.game_loop(), 500)
                self.screen.ontimer(lambda: self.t.clear(), 500)
            else:
                if i == 3:
                    self.t.color("red")
                elif i == 2:
                    self.t.color("orange")
                elif i == 1:
                    self.t.color("yellow")

                self.t.write(i, align="center", font=("Arial", 56, "bold"))
                self.screen.ontimer(lambda: timer(i - 1), 1000)

        timer(3)


    def player1_score_ui(self, p1_score):
        self.p1_score_ui = Turtle()
        self.p1_score_ui.clear()
        self.p1_score_ui.color(self.p1_color)
        self.p1_score_ui.hideturtle()
        self.p1_score_ui.penup()
        self.p1_score_ui.setposition(P1_SCORE_X_COORDINATE, SCORE_Y_COORDINATE)
        self.p1_score_ui.write(f"{p1_score}", font=SCORE_FONT_TEXT)


    def player2_score_ui(self, p2_score):
        self.p2_score_ui = Turtle()
        self.p2_score_ui.clear()
        self.p2_score_ui.color(self.p2_color)
        self.p2_score_ui.hideturtle()
        self.p2_score_ui.penup()
        self.p2_score_ui.setposition(P2_SCORE_X_COORDINATE, SCORE_Y_COORDINATE)
        self.p2_score_ui.write(f"{p2_score}", font=SCORE_FONT_TEXT)

    def game_winner(self,player, score):
        self.game_winner_ui.penup()
        self.game_winner_ui.color(player)
        self.game_winner_ui.setpos(0, 15)
        self.game_winner_ui.write(f"{player} Win", align=TEXT_ALIGNMENT, font=GAME_WINNER_FONT_TEXT)
        self.game_winner_ui.color("black")
        self.game_winner_ui.setpos(0, -10)
        self.game_winner_ui.write(f"Total Score: {score}", align=TEXT_ALIGNMENT, font=WINNER_FONT_TEXT)


    def show_main_menu(self):
        self.background.generate_menu_bg()
        self.play_button_UI(-101, -115, "START GAME")
        self.quit_button_UI(-160, -174)

    def show_retry_menu(self):
        self.background.generate_winner_bg()
        self.play_button_UI(-71, -85, "PLAY AGAIN")
        self.quit_button_UI(-130, -144)


    # button UI
    def play_button_UI(self, y1, y2, text):
        self.is_play_button = True
        self.play_button = Turtle()
        self.play_button.hideturtle()
        self.play_button.penup()
        self.play_button.goto(0, y1)
        self.play_button.shape("square")
        self.play_button.fillcolor("light gray")
        self.play_button.shapesize(stretch_wid=2, stretch_len=12)
        self.play_button.stamp()
        self.play_button.pencolor("black")
        self.play_button.goto(0, y2)
        self.play_button.write(text, align=TEXT_ALIGNMENT, font=BUTTON_FONT_TEXT)


    def quit_button_UI(self, y1, y2):
        self.quit_button = Turtle()
        self.quit_button.hideturtle()
        self.quit_button.penup()
        self.quit_button.goto(0, y1)
        self.quit_button.shape("square")
        self.quit_button.fillcolor("light gray")
        self.quit_button.shapesize(stretch_wid=2, stretch_len=12)
        self.quit_button.stamp()
        self.quit_button.pencolor("black")
        self.quit_button.goto(0, y2)
        self.quit_button.write("QUIT", align=TEXT_ALIGNMENT, font=BUTTON_FONT_TEXT)



    def logo_UI(self, gif_path):
        self.logo.shape(gif_path)
        self.logo.shapesize(10)