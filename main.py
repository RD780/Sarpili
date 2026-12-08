import pygame
import config
from board import Board
from snake import Snake,Apple


# Clasa principală care coordonează game loop-ul, evenimentele și stările jocului
class Game:
    def __init__(self):
        # Inițializează Pygame, fereastra de joc și ceasul pentru limitarea FPS-ului
        pygame.init()
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pygame.display.set_caption("Snake")
        self.clock = pygame.time.Clock()
        self.running = True

        # Inițializează modulul de randare și starea inițială a jocului
        self.board = Board(self.screen)
        self.state = config.STATE_MENU
        self.score = 0
        self.snake=Snake()
        self.apple=Apple()
        self.MOVE_EVENT=pygame.USEREVENT+1
        pygame.time.set_timer(self.MOVE_EVENT,config.SNAKE_STEP_MS)
        # Definește un eveniment custom (pygame.USEREVENT + 1) și pornește timer-ul cu intervalul config.SNAKE_STEP_MS pentru pașii șarpelui

        self.snake_body = [(10, 10), (9, 10), (8, 10)]
        self.apple_pos = (15, 10)

    def reset_game(self):
        # Resetează scorul și pornește o rundă nouă
        self.score = 0
        self.state = config.STATE_PLAYING
        self.snake.reset()
        self.apple.respawn(self.snake.body)
        pygame.time.set_timer(self.MOVE_EVENT,config.SNAKE_STEP_MS)
        # Reinițializează obiectele Snake și Apple (și resetează timer-ul la viteza normală)

    def handle_events(self):
        # Procesează toate evenimentele din coada Pygame (închidere, tastatură, timer)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)
            elif self.state == config.STATE_PLAYING and event.type == self.MOVE_EVENT:
                self.update_game_tick()
            #  Dacă event.type este timer-ul de mișcare și self.state == config.STATE_PLAYING,
            # apelează self.update_game_tick()

    def handle_keydown(self, key):
        # Gestionează input-ul de la tastatură în funcție de starea curentă a jocului
        if self.state == config.STATE_MENU:
            if key in (pygame.K_SPACE, pygame.K_RETURN):
                self.reset_game()
        elif self.state == config.STATE_PLAYING:
           if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PAUSED
           elif key in (pygame.K_UP,pygame.K_w):
               self.snake.change_direction(config.UP)
           elif key in (pygame.K_DOWN,pygame.K_s):
               self.snake.change_direction(config.DOWN)
           elif key in (pygame.K_LEFT,pygame.K_a):
               self.snake.change_direction(config.LEFT)
           elif key in (pygame.K_RIGHT,pygame.K_d):
               self.snake.change_direction(config.RIGHT)
        elif self.state == config.STATE_PAUSED:
            if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PLAYING
        elif self.state == config.STATE_GAME_OVER:
            if key in (pygame.K_r, pygame.K_SPACE):
                self.reset_game()

    def update_game_tick(self):
        self.snake.move()
        # 1. Mută șarpele în direcția curentă
        if self.snake.body[0] == self.apple.pos:
            self.snake.grow()
            self.score += 1
            self.apple.respawn(self.snake.body)
        # 2. Verifică dacă a mâncat mărul (crește șarpele, incrementează self.score, respawnează mărul)
        if self.snake.is_dead():
            self.state = config.STATE_GAME_OVER
        # 3. Verifică coliziunile cu pereții sau propriul corp -> setează self.state = config.STATE_GAME_OVER
        pass

    def run(self):
        # Bucla principală a jocului (rulează la config.FPS cadre pe secundă)
        while self.running:
            self.handle_events()
            self.screen.fill(config.HUD_BG_COLOR)
            #  Pasează pozițiile reale din Snake și Apple către board.render(...)
            self.board.render(self.state, self.snake.body, self.apple.pos, self.score)
            pygame.display.flip()
            self.clock.tick(config.FPS)

        # Închide curat toate modulele Pygame la ieșirea din buclă
        pygame.quit()


# Punctul de intrare al aplicației
if __name__ == "__main__":
    game = Game()
    game.run()