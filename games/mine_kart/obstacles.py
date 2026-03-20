import pygame
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from .settings import *

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, sprite_name, color):
        super().__init__()
        skin = SaveManager.get("current_skin", "default")
        self.image = AssetManager.get_image(f"skins/{skin}/mine_kart/sprites/{sprite_name}.png", use_alpha=True)
        if self.image:
            self.image = pygame.transform.scale(self.image, (32, 32))
        else:
            self.image = pygame.Surface((32, 32))
            self.image.fill(color)
        self.rect = self.image.get_rect(bottomleft=(x, y))
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect.x -= SCROLL_SPEED
        if self.rect.right < 0:
            self.kill()

class Barricade(Obstacle):
    def __init__(self, x, y):
        super().__init__(x, y, "barricade", COLOR_OBSTACLE)

class Slime(Obstacle):
    def __init__(self, x, y):
        super().__init__(x, y, "slime", (0, 255, 0))
