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
    def change_direction(self,new_direction):
        if not self.can_change_direction: #daca nu poate schimba directia nu o schimba
            return
        dx,dy=self.direction
        new_dx,new_dy=new_direction
        if dx+new_dx == 0 and dy+new_dy == 0:#daca merge in directie opusa nu se duce
            return
        self.direction = new_direction #se duce in directia respectiva
        self.can_change_direction = False #pt a nu face miscari bruste

    def move(self):
        cap_x,cap_y=self.body[0]
        dx,dy=self.direction
        self.body.insert(0,(cap_x+dx,cap_y+dy))
        if self.should_grow:
            self.should_grow = False
        else:
            self.body.pop()
        self.can_change_direction = True

    def grow(self):
        self.should_grow = True

    def is_dead(self):
        cap_x,cap_y=self.body[0]
        if cap_x <0 or cap_x>config.GRID_COLS-1 or cap_y <0 or cap_y>config.GRID_ROWS-1:
            return True
        if (cap_x,cap_y) in self.body[1:]:
            return True
        return False

class Apple:
    def __init__(self):
        self.pos=(15,10)
    def respawn(self,snake_body):
        if(len(snake_body)>=config.GRID_COLS*config.GRID_ROWS):
            return
        while True:
            x=random.randint(0,config.GRID_COLS-1)
            y=random.randint(0,config.GRID_ROWS-1)
            if (x,y) not in snake_body:
                self.pos=(x,y)
                break