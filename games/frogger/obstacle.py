# games/frogger/obstacle.py
import pygame
from .settings import GRID_SIZE, COLS, COLOR_CAR, COLOR_LOG

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, speed, color, width=GRID_SIZE):
        super().__init__()
        # Usamos uma largura opcional (ex: toras podem ser mais longas)
        self.image = pygame.Surface((width - 4, GRID_SIZE - 4))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        
        self.pos_x = x * GRID_SIZE
        self.pos_y = y * GRID_SIZE + 2
        self.speed = speed
        
        self.rect.topleft = (self.pos_x, self.pos_y)

    def update(self, dt):
        self.pos_x += self.speed
        
        # Wrap around (teleporte para o outro lado da tela)
        margin = GRID_SIZE * 3
        if self.speed > 0 and self.pos_x > (COLS * GRID_SIZE) + margin:
            self.pos_x = -self.rect.width - margin
        elif self.speed < 0 and self.pos_x < -self.rect.width - margin:
            self.pos_x = (COLS * GRID_SIZE) + margin
            
        self.rect.x = self.pos_x

class Vehicle(Obstacle):
    def __init__(self, x, y, speed):
        super().__init__(x, y, speed, COLOR_CAR)

class Log(Obstacle):
    def __init__(self, x, y, speed, width=GRID_SIZE * 2):
        super().__init__(x, y, speed, COLOR_LOG, width)
        self.speed = speed
