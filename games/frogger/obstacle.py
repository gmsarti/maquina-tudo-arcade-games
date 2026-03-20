# games/frogger/obstacle.py
import pygame
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from .settings import GRID_SIZE, COLS, COLOR_CAR, COLOR_LOG

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, speed, color, sprite_path=None, width=GRID_SIZE):
        super().__init__()
        skin = SaveManager.get("current_skin", "default")
        self.image = None
        
        if sprite_path:
            self.image = AssetManager.get_image(f"skins/{skin}/frogger/{sprite_path}", use_alpha=True)
            if self.image and speed < 0:
                self.image = pygame.transform.flip(self.image, True, False)
        
        if not self.image:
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
    def __init__(self, x, y, speed, type="sedan"):
        sprite = "car_sedan.png"
        if type == "sport": sprite = "car_sport.png"
        elif type == "truck": sprite = "truck.png"
        
        width = GRID_SIZE
        if type == "truck": width = GRID_SIZE * 2
        
        super().__init__(x, y, speed, COLOR_CAR, sprite, width)

class Log(Obstacle):
    def __init__(self, x, y, speed, width=GRID_SIZE * 2):
        sprite = "log_small.png"
        if width >= GRID_SIZE * 4: sprite = "log_large.png"
        elif width >= GRID_SIZE * 3: sprite = "log_medium.png"
        
        super().__init__(x, y, speed, COLOR_LOG, sprite, width)
        self.speed = speed
