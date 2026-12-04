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


        # 4. Definește un eveniment custom (USEREVENT) pentru pasul șarpelui
        #    și pornește timer-ul cu intervalul din config
        # 5. Instanțiază obiectul Board și obiectul Snake (sau un mock pentru test)
        # 6. Inițializează variabilele jocului: state = MENU, score = 0, running = True

    def reset_game(self):
        # 1. Reinițializează obiectul Snake în poziția de start
        # 2. Resetează scorul la 0
        # 3. Setează starea jocului pe PLAYING
        # 4. (Pregătire pentru viitor) Resetează timer-ul la viteza normală
        pass

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        # 3. Dacă evenimentul este timer-ul de mișcare ȘI starea este PLAYING:
        #    -> apelează update_game_tick()
        # 4. Dacă evenimentul este KEYDOWN:
        #    -> apelează handle_keydown(event.key)

    def handle_keydown(self, key):
        # 1. Dacă starea este MENU:
        #    -> la SPACE sau ENTER, apelează reset_game()
        # 2. Dacă starea este PLAYING:
        #    -> la P sau ESC, schimbă starea în PAUSED
        #    -> la săgeți sau WASD, trimite noua direcție către obiectul Snake
        # 3. Dacă starea este PAUSED:
        #    -> la P sau ESC, revino în starea PLAYING
        # 4. Dacă starea este GAME_OVER:
        #    -> la R sau SPACE, apelează reset_game()
        pass

    def update_game_tick(self):
        # 1. Cere obiectului Snake să avanseze cu un pas (move)
        # 2. Verifică dacă șarpele a ieșit din limitele tablei sau s-a lovit de sine
        # 3. Dacă a avut loc o coliziune, schimbă starea în GAME_OVER
        # 4. (Săptămânile 2-3) Aici vei adăuga verificările pentru mere, portale și power-up-uri
        pass

    def run(self):
        while self.running:
            self.handle_events()
            self.screen.fill(config.HUD_BG_COLOR)
            self.board.draw_grid()
            pygame.display.flip()
            self.clock.tick(config.FPS)

        pygame.quit()
        # 3. Apelează board.render(...) cu starea, corpul șarpelui și scorul curent
        # 4. Actualizează fereastra (display flip/update)
        # 5. Limitează iterația la FPS-ul din config folosind clock.tick(...)
        # 6. După ieșirea din buclă, închide curat Pygame (pygame.quit)


if __name__ == "__main__":
    game = Game()
    game.run()