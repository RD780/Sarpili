class Game:
    def __init__(self):
        # 1. Inițializează Pygame (inclusiv modulul de fonturi)
        # 2. Creează fereastra cu dimensiunile din config și setează titlul ei
        # 3. Inițializează ceasul (Clock) pentru limitarea la 60 FPS
        # 4. Definește un eveniment custom (USEREVENT) pentru pasul șarpelui
        #    și pornește timer-ul cu intervalul din config
        # 5. Instanțiază obiectul Board și obiectul Snake (sau un mock pentru test)
        # 6. Inițializează variabilele jocului: state = MENU, score = 0, running = True
        pass

    def reset_game(self):
        # 1. Reinițializează obiectul Snake în poziția de start
        # 2. Resetează scorul la 0
        # 3. Setează starea jocului pe PLAYING
        # 4. (Pregătire pentru viitor) Resetează timer-ul la viteza normală
        pass

    def handle_events(self):
        # 1. Parcurge toate evenimentele din coada Pygame
        # 2. Dacă evenimentul este QUIT -> setează running = False
        # 3. Dacă evenimentul este timer-ul de mișcare ȘI starea este PLAYING:
        #    -> apelează update_game_tick()
        # 4. Dacă evenimentul este KEYDOWN:
        #    -> apelează handle_keydown(event.key)
        pass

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
        # 1. Pornește bucla principală: cât timp running este True
        # 2. Apelează handle_events() pentru a procesa tastele și timer-ul
        # 3. Apelează board.render(...) cu starea, corpul șarpelui și scorul curent
        # 4. Actualizează fereastra (display flip/update)
        # 5. Limitează iterația la FPS-ul din config folosind clock.tick(...)
        # 6. După ieșirea din buclă, închide curat Pygame (pygame.quit)
        pass


if __name__ == "__main__":
    # Creează instanța Game și pornește metoda run()
    pass