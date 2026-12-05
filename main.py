import pygame
import config
from board import Board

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

        # TODO (coleg): Definește un eveniment custom (pygame.USEREVENT + 1) și pornește timer-ul
        # cu intervalul config.SNAKE_STEP_MS pentru pașii șarpelui
        # TODO (coleg): Înlocuiește datele temporare de mai jos cu instanțele reale Snake și Apple
        self.snake_body = [(10, 10), (9, 10), (8, 10)] # astea-s temporare ca sa testez eu chestii, poti sa le stergi
        self.apple_pos = (15, 10) # astea-s temporare ca sa testez eu chestii, poti sa le stergi

    def reset_game(self):
        # Resetează scorul și pornește o rundă nouă
        self.score = 0
        self.state = config.STATE_PLAYING
        # TODO (coleg): Reinițializează obiectele Snake și Apple (și resetează timer-ul la viteza normală)

    def handle_events(self):
        # Procesează toate evenimentele din coada Pygame (închidere, tastatură, timer)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)
            # TODO (coleg): Dacă event.type este timer-ul de mișcare și self.state == config.STATE_PLAYING,
            # apelează self.update_game_tick()

    def handle_keydown(self, key):
        # Gestionează input-ul de la tastatură în funcție de starea curentă a jocului
        if self.state == config.STATE_MENU:
            if key in (pygame.K_SPACE, pygame.K_RETURN):
                self.reset_game()
        elif self.state == config.STATE_PLAYING:
           if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PAUSED
            # TODO (coleg): Adaugă ramuri pentru WASD / săgeți și trimite direcția către obiectul Snake
        elif self.state == config.STATE_PAUSED:
            if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PLAYING
        elif self.state == config.STATE_GAME_OVER:
            if key in (pygame.K_r, pygame.K_SPACE):
                self.reset_game()

    def update_game_tick(self):
        # TODO (coleg): Execută un pas de logică la fiecare tick al timer-ului:
        # 1. Mută șarpele în direcția curentă
        # 2. Verifică dacă a mâncat mărul (crește șarpele, incrementează self.score, respawnează mărul)
        # 3. Verifică coliziunile cu pereții sau propriul corp -> setează self.state = config.STATE_GAME_OVER
        pass

    def run(self):
        # Bucla principală a jocului (rulează la config.FPS cadre pe secundă)
        while self.running:
            self.handle_events()
            self.screen.fill(config.HUD_BG_COLOR)
            # TODO (coleg): Pasează pozițiile reale din Snake și Apple către board.render(...)
            self.board.render(self.state, self.snake_body, self.apple_pos, self.score)
            pygame.display.flip()
            self.clock.tick(config.FPS)

        # Închide curat toate modulele Pygame la ieșirea din buclă
        pygame.quit()


# Punctul de intrare al aplicației
if __name__ == "__main__":
    game = Game()
    game.run()