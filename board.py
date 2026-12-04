class Board:
    def __init__(self, screen):
        # 1. Salvează referința către suprafața ferestrei (screen)
        # 2. Inițializează fonturile necesare (un font mic pentru HUD,
        #    unul mare pentru titluri de overlay și unul mediu pentru subtitluri)
        pass

    def grid_to_pixels(self, grid_x, grid_y):
        # 1. Înmulțește grid_x cu dimensiunea celulei pentru coordonata X în pixeli
        # 2. Înmulțește grid_y cu dimensiunea celulei și adună înălțimea HUD-ului
        #    pentru coordonata Y în pixeli
        # 3. Returnează perechea (pixel_x, pixel_y)
        pass

    def draw_cell(self, grid_x, grid_y, color, padding=0):
        # 1. Convertește (grid_x, grid_y) în pixeli folosind grid_to_pixels
        # 2. Construiește dreptunghiul celulei, ajustat cu padding (opțional,
        #    ca segmentele șarpelui să nu pară lipite complet între ele)
        # 3. Desenează dreptunghiul pe ecran cu culoarea dată (eventual cu colțuri rotunjite)
        pass

    def draw_grid(self):
        # 1. Parcurge fiecare coloană (x) și fiecare rând (y) al grilei
        # 2. Alege una dintre cele două culori ale tablei în funcție de (x + y) % 2
        # 3. Apelează draw_cell pentru a desena pătrățelul respectiv
        pass

    def draw_hud(self, score, state):
        # 1. Desenează dreptunghiul de fundal al barei de HUD în partea de sus (y = 0)
        # 2. Desenează o linie subțire de separare între HUD și tabla de joc
        # 3. Randează textul cu scorul curent (ex: aliniat la stânga)
        # 4. Randează un text placeholder în dreapta (ex: starea curentă sau
        #    zona rezervată pentru viitorul power-up activ)
        pass

    def draw_snake(self, snake_body):
        # 1. Verifică dacă lista de segmente nu este goală
        # 2. Desenează primul element (capul) cu culoarea distinctă de cap
        #    folosind draw_cell (cu un mic padding)
        # 3. Parcurge restul segmentelor (de la indexul 1 încolo) și desenează-le
        #    cu culoarea corpului
        pass

    def draw_overlay(self, title, subtitle):
        # 1. Creează o suprafață semi-transparentă (cu canal alpha) de dimensiunea ferestrei
        #    și afișeaz-o peste tablă, ca fundalul să rămână vizibil estompat
        # 2. Randează textul principal (title) centrat pe ecran
        # 3. Randează textul secundar (subtitle) centrat sub titlu
        pass

    def render(self, state, snake_body, score):
        # 1. Apelează draw_grid() pentru a redesena fundalul tablei
        # 2. Apelează draw_snake(snake_body) pentru a desena șarpele peste tablă
        # 3. Apelează draw_hud(score, state) pentru bara de sus
        # 4. Dacă starea este MENU, apelează draw_overlay cu mesajul de start
        # 5. Dacă starea este PAUSED, apelează draw_overlay cu mesajul de pauză
        # 6. Dacă starea este GAME_OVER, apelează draw_overlay cu scorul și mesajul de restart
        pass