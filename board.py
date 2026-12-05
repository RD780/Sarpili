import pygame
import config

# Clasa responsabilă exclusiv de randarea grafică (tablă, HUD, șarpe, măr, ecrane de stare)
class Board:
    def __init__(self, screen):
        # Salvează suprafața ferestrei și inițializează fonturile folosite în UI
        self.screen = screen
        self.font_hud = pygame.font.SysFont(None, 28)
        self.font_title = pygame.font.SysFont(None, 60)
        self.font_subtitle = pygame.font.SysFont(None, 28)

    def grid_to_pixels(self, grid_x, grid_y):
        # Convertește coordonatele de grid (coloană, rând) în pixeli,
        # ținând cont de offset-ul barei de HUD din partea de sus
        pixel_x = grid_x * config.CELL_SIZE
        pixel_y = grid_y * config.CELL_SIZE + config.HUD_HEIGHT
        return pixel_x, pixel_y

    def draw_cell(self, grid_x, grid_y, color, padding=0):
        # Desenează o singură celulă din grid, cu opțiune de padding interior
        (px, py) = self.grid_to_pixels(grid_x, grid_y)
        celula = pygame.Rect(px, py, config.CELL_SIZE, config.CELL_SIZE)

        # Dacă există padding, micșorează dreptunghiul uniform din toate cele 4 laturi
        if padding > 0:
            celula.left = px + padding
            celula.top = py + padding
            celula.width = celula.height = config.CELL_SIZE - 2 * padding

        pygame.draw.rect(self.screen, color, celula)

    def draw_grid(self):
        # Desenează tabla de joc alternând culorile în stil tablă de șah
        for y in range(config.GRID_ROWS):
            for x in range(config.GRID_COLS):
                if (x + y) % 2 == 0:
                    self.draw_cell(x, y, config.GRID_COLOR_1)
                else:
                    self.draw_cell(x, y, config.GRID_COLOR_2)

    def draw_hud(self, score, state):
        # Desenează fundalul barei de HUD și linia de separare față de tablă
        hud = pygame.Rect(0, 0, config.WINDOW_WIDTH, config.HUD_HEIGHT)
        pygame.draw.rect(self.screen, config.HUD_BG_COLOR, hud)

        pygame.draw.line(self.screen, config.HUD_BORDER_COLOR, (0, config.HUD_HEIGHT),
                         (config.WINDOW_WIDTH, config.HUD_HEIGHT), 2)

        # Afișează scorul curent aliniat la stânga, centrat vertical în HUD
        score_surface = self.font_hud.render(f"Score: {score}", True, config.TEXT_COLOR)
        score_rect = score_surface.get_rect(midleft=(20, config.HUD_HEIGHT // 2))
        self.screen.blit(score_surface, score_rect)

        # Pregătește textul stării curente aliniat la dreapta în HUD
        state_surface = self.font_hud.render(f"State: {state.replace('_', ' ').upper()}", True, config.TEXT_COLOR)
        state_rect = state_surface.get_rect(midright=(config.WINDOW_WIDTH - 20, config.HUD_HEIGHT // 2))
        self.screen.blit(state_surface, state_rect)

    def draw_snake(self, snake_body):
        # Nu desenează nimic dacă lista/coada de segmente este goală sau None
        if not snake_body:
            return

        # Desenează capul șarpelui (primul element, index 0) cu o culoare distinctă
        x,y = snake_body[0]
        self.draw_cell(x, y, config.SNAKE_HEAD_COLOR, padding = 2)

        # Desenează restul segmentelor din corpul șarpelui
        for i, (x, y) in enumerate(snake_body):
            if i != 0:
                self.draw_cell(x, y, config.SNAKE_BODY_COLOR, padding=2)

    def draw_apple(self, apple_pos):
        # Desenează mărul la poziția (x, y) din grid, dacă aceasta există
        if not apple_pos:
            return

        self.draw_cell(apple_pos[0], apple_pos[1], config.APPLE_COLOR, padding = 4)

    def draw_overlay(self, title, subtitle):
        # Creează o suprafață separată cu canal alpha (SRCALPHA) pentru efectul semi-transparent
        overlay = pygame.Surface((config.WINDOW_WIDTH, config.WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill(config.OVERLAY_COLOR)
        self.screen.blit(overlay, (0, 0))

        # Afișează titlul principal centrat pe ecran
        title_surface = self.font_title.render(title, True, config.TEXT_COLOR)
        title_rect = title_surface.get_rect(center=(config.WINDOW_WIDTH // 2, config.WINDOW_HEIGHT // 2 - 30))
        self.screen.blit(title_surface, title_rect)

        # Afișează subtitlul centrat sub titlu
        subtitle_surface = self.font_subtitle.render(subtitle, True, config.TEXT_COLOR)
        subtitle_rect = subtitle_surface.get_rect(center=(config.WINDOW_WIDTH // 2, config.WINDOW_HEIGHT // 2 + 25))
        self.screen.blit(subtitle_surface, subtitle_rect)

    def render(self, state, snake_body, apple_pos, score):
        # Desenează toate elementele jocului în ordinea straturilor (de jos în sus)
        self.draw_grid()
        self.draw_apple(apple_pos)
        self.draw_snake(snake_body)
        self.draw_hud(score, state)

        # Afișează overlay-ul corespunzător dacă jocul nu este în desfășurare
        if state == config.STATE_MENU:
            self.draw_overlay("SNAKE", "Press SPACE to start")
        elif state == config.STATE_PAUSED:
            self.draw_overlay("PAUSED", "Press P to resume")
        elif state == config.STATE_GAME_OVER:
            self.draw_overlay("GAME OVER", f"Score: {score} | Press R to restart")