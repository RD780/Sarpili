import random
import pygame
import config
from board import Board
from snake import Snake, Apple


class Game:
    DIRECTION_KEYS = {
        pygame.K_UP: config.UP,
        pygame.K_w: config.UP,
        pygame.K_DOWN: config.DOWN,
        pygame.K_s: config.DOWN,
        pygame.K_LEFT: config.LEFT,
        pygame.K_a: config.LEFT,
        pygame.K_RIGHT: config.RIGHT,
        pygame.K_d: config.RIGHT,
    }

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pygame.display.set_caption("Snake")
        self.clock = pygame.time.Clock()
        self.running = True

        self.board = Board(self.screen)
        self.state = config.STATE_MENU
        self.score = 0
        self.snake = Snake()
        self.apple = Apple()
        self.apple2=Apple()
        self.apple_eaten=0
        self.apple.ticks=0
        self.faster=config.SNAKE_STEP_MS
        self.MOVE_EVENT = pygame.USEREVENT + 1
        pygame.time.set_timer(self.MOVE_EVENT, config.SNAKE_STEP_MS)

        self.cyclic_board = False
        self.walls_enabled = False
        self.portals_enabled = False
        self.walls = set()
        self.portals = []

    def get_safe_spawn_cells(self):
        return {(8, 10), (9, 10), (10, 10), (11, 10), (12, 10), (13, 10)} | set(self.snake.body)

    def get_occupied_cells(self):
        portal_cells = {pos for pair in self.portals for pos in pair}
        return set(self.snake.body) | self.walls | portal_cells

    def generate_walls(self, forbidden):
        walls = set()
        neighbors = (config.UP, config.DOWN, config.LEFT, config.RIGHT)

        for _ in range(config.WALL_CLUSTERS):
            for _ in range(60):
                length = random.choice((2, 3))
                dx, dy = random.choice((config.RIGHT, config.DOWN))
                start_x = random.randint(1, config.GRID_COLS - 2 - (length - 1) * dx)
                start_y = random.randint(1, config.GRID_ROWS - 2 - (length - 1) * dy)
                cluster = [(start_x + i * dx, start_y + i * dy) for i in range(length)]

                if any((x, y) in forbidden or (x, y) in walls for x, y in cluster):
                    continue
                if any((x + nx, y + ny) in walls for x, y in cluster for nx, ny in neighbors):
                    continue

                walls.update(cluster)
                break

        return walls

    def generate_portals(self, forbidden):
        free_cells = [
            (x, y)
            for x in range(1, config.GRID_COLS - 1)
            for y in range(1, config.GRID_ROWS - 1)
            if (x, y) not in forbidden
        ]
        if len(free_cells) < 2:
            return []

        for _ in range(60):
            pos_a, pos_b = random.sample(free_cells, 2)
            if abs(pos_a[0] - pos_b[0]) + abs(pos_a[1] - pos_b[1]) >= 6:
                return [(pos_a, pos_b)]

        return [tuple(random.sample(free_cells, 2))]

    def refresh_board_objects(self):
        safe = self.get_safe_spawn_cells()
        self.walls = self.generate_walls(safe) if self.walls_enabled else set()
        self.portals = self.generate_portals(safe | self.walls) if self.portals_enabled else []

        if self.apple.pos in self.get_occupied_cells():
            self.apple.respawn(self.get_occupied_cells())

    def return_to_menu(self):
        self.state = config.STATE_MENU
        self.score = 0
        self.apple_eaten=0
        self.faster=config.SNAKE_STEP_MS
        self.snake.reset()
        self.refresh_board_objects()

    def reset_game(self):
        self.score = 0
        self.state = config.STATE_PLAYING
        self.snake.reset()
        self.refresh_board_objects()
        self.apple.respawn(self.get_occupied_cells())
        self.apple_eaten = 0
        self.faster = config.SNAKE_STEP_MS
        self.apple2.respawn(self.get_occupied_cells()|{self.apple.pos})
        pygame.time.set_timer(self.MOVE_EVENT, config.SNAKE_STEP_MS)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)
            elif self.state == config.STATE_PLAYING and event.type == self.MOVE_EVENT:
                self.update_game_tick()

    def handle_keydown(self, key):
        if self.state == config.STATE_MENU:
            if key in (pygame.K_SPACE, pygame.K_RETURN):
                self.reset_game()
            elif key == pygame.K_m:
                self.cyclic_board = not self.cyclic_board
            elif key == pygame.K_w:
                self.walls_enabled = not self.walls_enabled
                self.refresh_board_objects()
            elif key == pygame.K_p:
                self.portals_enabled = not self.portals_enabled
                self.portals = (
                    self.generate_portals(self.get_safe_spawn_cells() | self.walls)
                    if self.portals_enabled
                    else []
                )
                if self.apple.pos in self.get_occupied_cells():
                    self.apple.respawn(self.get_occupied_cells())
        elif self.state == config.STATE_PLAYING:
            if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PAUSED
            elif key in self.DIRECTION_KEYS:
                self.snake.change_direction(self.DIRECTION_KEYS[key])
        elif self.state == config.STATE_PAUSED:
            if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = config.STATE_PLAYING
            elif key == pygame.K_m:
                self.return_to_menu()
        elif self.state == config.STATE_GAME_OVER:
            if key in (pygame.K_r, pygame.K_SPACE):
                self.reset_game()
            elif key == pygame.K_m:
                self.return_to_menu()

    def update_game_tick(self):
        self.snake.move()
        if self.cyclic_board:
            cap_x, cap_y = self.snake.body[0]
            self.snake.body[0] = (cap_x % config.GRID_COLS, cap_y % config.GRID_ROWS)
        for pos_a, pos_b in self.portals:
            if self.snake.body[0] == pos_a:
                self.snake.body[0] = pos_b
                break
            if self.snake.body[0] == pos_b:
                self.snake.body[0] = pos_a
                break
        for apple in (self.apple,self.apple2):
            apple.ticks+=1
            if self.snake.body[0] == apple.pos:
                if apple.tip == "normal" :
                    self.snake.grow()
                    self.score += 1
                    self.apple_eaten += 1
                    if self.apple_eaten % 5 ==0:
                        self.faster=max(60,self.faster-5)
                        pygame.time.set_timer(pygame.USEREVENT+1, self.faster)
                elif apple.tip == "aur" :
                    self.snake.grow()
                    self.score += 3
                    self.apple_eaten += 1
                    if self.apple_eaten % 5 ==0:
                        self.faster=max(60,self.faster-5)
                        pygame.time.set_timer(pygame.USEREVENT+1, self.faster)
                elif apple.tip == "otravit" :
                    self.snake.shrink()
                    self.score =max(0, self.score - 2)
                elif apple.tip == "dietetic" :
                    self.snake.shrink()
                    self.score +=1
                    self.apple_eaten += 1
                    if self.apple_eaten % 5 ==0:
                        self.faster=max(60,self.faster-5)
                        pygame.time.set_timer(pygame.USEREVENT+1, self.faster)
                apple.respawn(self.get_occupied_cells()|{self.apple.pos,self.apple2.pos})
            else:
                if apple.tip != "normal" :
                    if apple.ticks>=40:
                        apple.respawn(self.get_occupied_cells()|{self.apple.pos,self.apple2.pos})
        if self.snake.is_dead() or self.snake.body[0] in self.walls:
            self.state = config.STATE_GAME_OVER

    def run(self):
        while self.running:
            self.handle_events()
            self.screen.fill(config.HUD_BG_COLOR)
            self.board.render(
                self.state,
                self.snake.body,
                self.apple.pos,
                self.apple.tip,
                self.apple2.pos,
                self.apple2.tip,
                self.score,
                walls=self.walls,
                portals=self.portals,
                cyclic=self.cyclic_board,
                walls_enabled=self.walls_enabled,
                portals_enabled=self.portals_enabled,
            )
            pygame.display.flip()
            self.clock.tick(config.FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
