import pygame
import config
from board import Board

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pygame.display.set_caption("Snake")
        self.clock = pygame.time.Clock()
        self.running = True
        self.board = Board(self.screen)
        self.state = config.STATE_MENU
        self.score = 0
        self.snake_body = [(10, 10), (9, 10), (8, 10)] # astea-s temporare ca sa testez eu chestii, poti sa le stergi
        self.apple_pos = (15, 10) # astea-s temporare ca sa testez eu chestii, poti sa le stergi

    def reset_game(self):
        self.score = 0
        self.state = config.STATE_PLAYING

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key):
        if self.state == config.STATE_MENU:
            if key in (pygame.K_SPACE, pygame.K_RETURN):
                self.reset_game()
        elif self.state == config.STATE_PLAYING:
           if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PAUSED
        elif self.state == config.STATE_PAUSED:
            if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PLAYING
        elif self.state == config.STATE_GAME_OVER:
            if key in (pygame.K_r, pygame.K_SPACE):
                self.reset_game()

    def update_game_tick(self):

        pass

    def run(self):
        while self.running:
            self.handle_events()
            self.screen.fill(config.HUD_BG_COLOR)
            self.board.render(self.state, self.snake_body, self.apple_pos, self.score)
            pygame.display.flip()
            self.clock.tick(config.FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()