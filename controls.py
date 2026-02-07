# Define controller

PLAY_CLICK_AREA_MAIN =  (-120, 120, -120, -80)
QUIT_CLICK_AREA_MAIN = (-120, 120, -180, -140)
PLAY_CLICK_AREA_RETRY =  (-120, 120, -92, -65)
QUIT_CLICK_AREA_RETRY = (-120, 120, -151, -110)

class Controls:
    def __init__(self, screen, p1_paddle, p2_paddle, game_logic, game_ui, background):
        self.screen = screen
        self.p1_paddle = p1_paddle
        self.p2_paddle = p2_paddle
        self.game_logic = game_logic
        self.game_ui = game_ui
        self.background = background
        self.screen.listen()
        self.screen.onclick(self.click_handler_main, 1)
        self.is_main_button = True
        self.is_retry_button = False
        self.is_move_enable = False



    def enable_movement(self, move_state):
        self.is_move_enable = move_state
        if self.is_move_enable:
            self.screen.onkeypress(key="w", fun=self.p1_paddle.move_paddle_up)
            self.screen.onkeypress(key="s", fun=self.p1_paddle.move_paddle_down)
            self.screen.onkeypress(key="Up", fun=self.p2_paddle.move_paddle_up)
            self.screen.onkeypress(key="Down", fun=self.p2_paddle.move_paddle_down)


    def clickable_coordinates(self, bounds, x, y):
        xmin, xmax, ymin, ymax = bounds
        return xmin < x < xmax and ymin < y < ymax


    def click_handler_main(self, x, y):
        self.is_retry_button = self.game_logic.check_retry()
        if self.clickable_coordinates(PLAY_CLICK_AREA_MAIN , x, y) and self.is_main_button:
            self.is_main_button = False
            is_game_running = True
            self.game_ui.countdown(is_game_running)
            self.game_ui.logo.hideturtle()
            self.game_ui.play_button.clear()
            self.game_ui.quit_button.clear()
            self.background.game_menu_bg.clear()
            self.screen.update()

        elif self.clickable_coordinates(QUIT_CLICK_AREA_MAIN , x, y) and self.is_main_button:
            self.screen.bye()

        elif self.clickable_coordinates(PLAY_CLICK_AREA_RETRY , x, y) and self.is_retry_button:
            self.is_main_button = False
            is_game_running = True
            self.game_logic.game_reset()
            self.game_ui.countdown(is_game_running)
            self.game_ui.logo.hideturtle()
            self.game_ui.play_button.clear()
            self.game_ui.quit_button.clear()
            self.background.game_winner_bg.clear()
            self.game_ui.game_winner_ui.clear()

            self.screen.update()

        elif self.clickable_coordinates(QUIT_CLICK_AREA_RETRY , x, y) and self.is_retry_button:
            self.screen.bye()
        else:
            print(self.is_main_button)
            print(f"{x} | {y}")

