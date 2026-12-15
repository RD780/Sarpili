import random
import config


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.body = [(10, 10), (9, 10), (8, 10)]
        self.direction = config.RIGHT
        self.can_change_direction = True
        self.should_grow = False

    def change_direction(self, new_direction):
        if not self.can_change_direction or new_direction == self.direction:
            return
        dx, dy = self.direction
        new_dx, new_dy = new_direction
        if dx + new_dx == 0 and dy + new_dy == 0:
            return
        self.direction = new_direction
        self.can_change_direction = False

    def move(self):
        cap_x, cap_y = self.body[0]
        dx, dy = self.direction
        self.body.insert(0, (cap_x + dx, cap_y + dy))
        if self.should_grow:
            self.should_grow = False
        else:
            self.body.pop()
        self.can_change_direction = True

    def grow(self):
        self.should_grow = True

    def shrink(self):
        if len(self.body)>2:
            return
        self.body.pop()

    def is_dead(self):
        cap_x, cap_y = self.body[0]
        out_of_bounds = not (0 <= cap_x < config.GRID_COLS and 0 <= cap_y < config.GRID_ROWS)
        return out_of_bounds or (cap_x, cap_y) in self.body[1:]

tip_mere=["normal","aur","otravit","dietetic"]
class Apple:
    def __init__(self):
        self.pos = (15, 10)
        self.tip="normal"
        self.ticks=0

    def respawn(self, occupied):
        self.ticks=0
        self.tip=random.choices(tip_mere,[60,15,10,15])[0]
        if len(occupied) >= config.GRID_COLS * config.GRID_ROWS:
            return
        while True:
            x = random.randint(0, config.GRID_COLS - 1)
            y = random.randint(0, config.GRID_ROWS - 1)
            if (x, y) not in occupied:
                self.pos = (x, y)
                break
