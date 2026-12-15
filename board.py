import pygame
import config


class Board:
    def __init__(self, screen):
        self.screen = screen
        self.font_hud = pygame.font.SysFont(None, 28)
        self.font_title = pygame.font.SysFont(None, 60)
        self.font_subtitle = pygame.font.SysFont(None, 28)

    def grid_to_pixels(self, grid_x, grid_y):
        return grid_x * config.CELL_SIZE, grid_y * config.CELL_SIZE + config.HUD_HEIGHT

    def draw_cell(self, grid_x, grid_y, color, padding=0):
        px, py = self.grid_to_pixels(grid_x, grid_y)
        size = config.CELL_SIZE - 2 * padding
        pygame.draw.rect(self.screen, color, pygame.Rect(px + padding, py + padding, size, size))

    def draw_grid(self):
        for y in range(config.GRID_ROWS):
            for x in range(config.GRID_COLS):
                color = config.GRID_COLOR_1 if (x + y) % 2 == 0 else config.GRID_COLOR_2
                self.draw_cell(x, y, color)

    def draw_hud(self, score, state, cyclic=False):
        pygame.draw.rect(self.screen, config.HUD_BG_COLOR, pygame.Rect(0, 0, config.WINDOW_WIDTH, config.HUD_HEIGHT))
        pygame.draw.line(
            self.screen,
            config.HUD_BORDER_COLOR,
            (0, config.HUD_HEIGHT),
            (config.WINDOW_WIDTH, config.HUD_HEIGHT),
            2,
        )

        score_surface = self.font_hud.render(f"Score: {score}", True, config.TEXT_COLOR)
        self.screen.blit(score_surface, score_surface.get_rect(midleft=(20, config.HUD_HEIGHT // 2)))

        mode_text = "CYCLIC" if cyclic else "ACYCLIC"
        mode_surface = self.font_hud.render(f"Mode: {mode_text}", True, config.TEXT_COLOR)
        self.screen.blit(mode_surface, mode_surface.get_rect(center=(config.WINDOW_WIDTH // 2, config.HUD_HEIGHT // 2)))

        state_surface = self.font_hud.render(f"State: {state.replace('_', ' ').upper()}", True, config.TEXT_COLOR)
        self.screen.blit(state_surface, state_surface.get_rect(midright=(config.WINDOW_WIDTH - 20, config.HUD_HEIGHT // 2)))

    def draw_walls(self, walls):
        if not walls:
            return

        for x, y in walls:
            self.draw_cell(x, y, config.WALL_COLOR, padding=1)
            px, py = self.grid_to_pixels(x, y)
            wall_rect = pygame.Rect(px + 1, py + 1, config.CELL_SIZE - 2, config.CELL_SIZE - 2)
            pygame.draw.rect(self.screen, config.WALL_BORDER_COLOR, wall_rect, 2)

    def _draw_portal_ring(self, grid_pos, color):
        px, py = self.grid_to_pixels(*grid_pos)
        center = (px + config.CELL_SIZE // 2, py + config.CELL_SIZE // 2)
        pygame.draw.circle(self.screen, config.PORTAL_INNER_COLOR, center, config.CELL_SIZE // 2 - 4)
        pygame.draw.circle(self.screen, color, center, config.CELL_SIZE // 2 - 2, 4)
        pygame.draw.circle(self.screen, color, center, 3)

    def draw_portals(self, portals):
        if not portals:
            return

        for pos_a, pos_b in portals:
            self._draw_portal_ring(pos_a, config.PORTAL_A_COLOR)
            self._draw_portal_ring(pos_b, config.PORTAL_B_COLOR)

    def _draw_dashed_line(self, start, end, color, width=3, dash=12, gap=10):
        x1, y1 = start
        x2, y2 = end
        dx, dy = x2 - x1, y2 - y1
        length = max(abs(dx), abs(dy))
        if length == 0:
            return

        ux, uy = dx / length, dy / length
        pos = 0
        while pos < length:
            seg_end = min(pos + dash, length)
            p1 = (round(x1 + ux * pos), round(y1 + uy * pos))
            p2 = (round(x1 + ux * seg_end), round(y1 + uy * seg_end))
            pygame.draw.line(self.screen, color, p1, p2, width)
            pos += dash + gap

    def draw_border(self, cyclic=False):
        top = config.HUD_HEIGHT
        width = config.WINDOW_WIDTH
        height = config.GRID_ROWS * config.CELL_SIZE

        if not cyclic:
            pygame.draw.rect(self.screen, config.BORDER_ACYCLIC_COLOR, pygame.Rect(0, top, width, height), 4)
            return

        right = width - 2
        bottom = top + height - 2
        self._draw_dashed_line((1, top + 1), (right, top + 1), config.BORDER_CYCLIC_COLOR)
        self._draw_dashed_line((1, bottom), (right, bottom), config.BORDER_CYCLIC_COLOR)
        self._draw_dashed_line((1, top + 1), (1, bottom), config.BORDER_CYCLIC_COLOR)
        self._draw_dashed_line((right, top + 1), (right, bottom), config.BORDER_CYCLIC_COLOR)

    def draw_snake(self, snake_body):
        if not snake_body:
            return

        self.draw_cell(*snake_body[0], config.SNAKE_HEAD_COLOR, padding=2)
        for x, y in snake_body[1:]:
            self.draw_cell(x, y, config.SNAKE_BODY_COLOR, padding=2)

    def draw_apple(self, apple_pos,tip):
        color=config.APPLE_COLOR
        if tip =="normal":
            color=config.APPLE_COLOR
        elif tip == "aur":
            color=config.APPLE_GOLD_COLOR
        elif tip == "otravit":
            color=config.APPLE_POISON_COLOR
        elif tip == "dietetic":
            color=config.APPLE_DIET_COLOR
        if apple_pos:
            self.draw_cell(*apple_pos, color, padding=4)

    def draw_overlay(self, title, subtitle):
        overlay = pygame.Surface((config.WINDOW_WIDTH, config.WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill(config.OVERLAY_COLOR)
        self.screen.blit(overlay, (0, 0))

        lines = [subtitle] if isinstance(subtitle, str) else list(subtitle)
        center_x = config.WINDOW_WIDTH // 2
        center_y = config.WINDOW_HEIGHT // 2
        title_y = center_y - 30 if len(lines) <= 1 else center_y - (len(lines) * 17 + 25)
        first_line_y = center_y + 25 if len(lines) <= 1 else title_y + 62

        title_surface = self.font_title.render(title, True, config.TEXT_COLOR)
        self.screen.blit(title_surface, title_surface.get_rect(center=(center_x, title_y)))

        for index, line in enumerate(lines):
            color = config.ACCENT_TEXT_COLOR if len(lines) > 1 and index == len(lines) - 1 else config.TEXT_COLOR
            line_surface = self.font_subtitle.render(line, True, color)
            self.screen.blit(line_surface, line_surface.get_rect(center=(center_x, first_line_y + index * 34)))

    def render(self, state, snake_body,apple_pos,apple_tip,apple2_pos,apple2_tip, score, walls=None, portals=None,
               cyclic=False, walls_enabled=False, portals_enabled=False):
        self.draw_grid()
        self.draw_walls(walls)
        self.draw_portals(portals)
        self.draw_apple(apple_pos,apple_tip)
        self.draw_apple(apple2_pos,apple2_tip)
        self.draw_snake(snake_body)
        self.draw_hud(score, state, cyclic)
        self.draw_border(cyclic)

        if state == config.STATE_MENU:
            self.draw_overlay("SNAKE", [
                f"[M] Board: {'CYCLIC' if cyclic else 'ACYCLIC'}",
                f"[W] Walls: {'ON' if walls_enabled else 'OFF'}",
                f"[P] Portals: {'ON' if portals_enabled else 'OFF'}",
                "Press SPACE to start",
            ])
        elif state == config.STATE_PAUSED:
            self.draw_overlay("PAUSED", "Press P to resume | M for menu")
        elif state == config.STATE_GAME_OVER:
            self.draw_overlay("GAME OVER", [f"Score: {score}", "Press R to restart | M for menu"])
