import random


GAP = 20
PADDLE_HEIGHT = 40
PLAY_AREA_MIN_CORX = -460
PLAY_AREA_MAX_CORX = 455
WINNER_POINTS = 2
ANGLE = ["up", "down"]

"""TO DO Game Over and add speed"""

class GameLogic:
    def __init__(self, screen, game_ui, top_wall, bot_wall, p1_paddle, p2_paddle, background):
        self.screen = screen
        self.game_ui = game_ui
        self.p1_score = 0
        self.p2_score = 0
        self.top_wall = top_wall
        self.bot_wall = bot_wall
        self.p1_paddle = p1_paddle
        self.p2_paddle = p2_paddle
        self.background = background
        self.ball = None
        self.controls = None
        self.is_play_again = False
        self.ball_speed = 10
        self.bounce = 0

    def get_ball(self, ball):
        self.ball = ball

    def get_controls(self, controls):
        self.controls = controls


    def game_initialized(self):
        paddle_move = True
        self.controls.enable_movement(paddle_move)
        self.background.generate_mid_line()


    def game_loop(self):
        self.screen.update()
        self.game_initialized()
        is_round_start = True


        while is_round_start:
            is_round_start = self.ball.ball_movement()


    def if_ball_hit_wall(self, ball_ycor, current_angle):
        if ball_ycor == self.top_wall.ycor() - GAP:
            return "down"
        elif ball_ycor == self.bot_wall.ycor() + GAP:
            return "up"
        else:
            return current_angle

    def if_ball_hit_paddle(self, ball_xcor,  ball_ycor, ball_direction):
        p1_paddle_xcor = self.p1_paddle.xcor() + GAP
        p2_paddle_xcor = self.p2_paddle.xcor() - GAP
        self.p1_paddle_max = self.p1_paddle.ycor() + PADDLE_HEIGHT
        self.p1_paddle_min = self.p1_paddle.ycor() - PADDLE_HEIGHT
        self.p2_paddle_max = self.p2_paddle.ycor() + PADDLE_HEIGHT
        self.p2_paddle_min = self.p2_paddle.ycor() - PADDLE_HEIGHT

        if ball_xcor == p1_paddle_xcor:
            if self.p1_paddle_min <= ball_ycor <= self.p1_paddle_max:
                self.bounce += 1
                self.add_speed()
                return "right"
            else:
                return ball_direction

        elif ball_xcor == p2_paddle_xcor:
            if self.p2_paddle_min <= ball_ycor <= self.p2_paddle_max:
                self.bounce += 1
                self.add_speed()
                return "left"
            else:
                return ball_direction
        else:
            return ball_direction


    def if_ball_not_catch(self , ball_xcor):
        if PLAY_AREA_MIN_CORX < ball_xcor < PLAY_AREA_MAX_CORX:
            return True
        elif ball_xcor == PLAY_AREA_MIN_CORX:
            self.match_reset()
            self.p2_add_score()
            self.ball.ball_angle = random.choice(ANGLE)
            self.ball.ball_direction = "right"
            self.ball_speed = 10
            self.bounce = 0
            return self.check_scores()

        elif ball_xcor >= PLAY_AREA_MAX_CORX:
            self.match_reset()
            self.p1_add_score()
            self.ball.ball_angle = random.choice(ANGLE)
            self.ball.ball_direction = "left"
            self.ball_speed = 10
            self.bounce = 0
            return self.check_scores()

    def match_reset(self):
        self.ball.goto(0, 0)
        self.screen.update()


    def p1_add_score(self):
        self.p1_score += 1


    def p2_add_score(self):
        self.p2_score += 1


    def game_timer(self):
        pass

    def check_scores(self):
        if self.p1_score == WINNER_POINTS or self.p2_score == WINNER_POINTS:
            self.is_play_again = True
            self.game_ui.update_score()
            self.game_ui.show_retry_menu()

            self.ball.hideturtle()
            self.check_winner()
            return False
        else:
            self.game_ui.update_score()
            return True


    def check_winner(self):
        if self.p1_score > self.p2_score:
            self.game_ui.game_winner("Red", self.p1_score)
        else:
            self.game_ui.game_winner("Blue", self.p2_score)

    def check_retry(self):
        return self.is_play_again


    def game_reset(self):
        self.p1_score = 0
        self.p2_score = 0
        self.game_ui.p1_score_ui.clear()
        self.game_ui.p2_score_ui.clear()
        self.screen.update()
        self.ball.ball_is_moving = True

    def add_speed(self):
        print(self.ball_speed)
        print(self.bounce)
        if (self.bounce % 3) == 0:
            self.ball_speed -= 1



