import pygame
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from .settings import *

class Collectible(pygame.sprite.Sprite):
    def __init__(self, x, y, sprite_name, color, size=(16, 16)):
        super().__init__()
        skin = SaveManager.get("current_skin", "default")
        self.image = AssetManager.get_image(f"skins/{skin}/mine_kart/sprites/{sprite_name}.png", use_alpha=True)
        if self.image:
            self.image = pygame.transform.scale(self.image, size)
        else:
            self.image = pygame.Surface(size)
            self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = pygame.mask.from_surface(self.image)
        self.value = 10

    def update(self):
        self.rect.x -= SCROLL_SPEED
        if self.rect.right < 0:
            self.kill()

class Coin(Collectible):
    def __init__(self, x, y):
        super().__init__(x, y, "coin", COLOR_COIN)
        self.value = 10

class Gem(Collectible):
    def __init__(self, x, y):
        super().__init__(x, y, "gem", (0, 255, 255), size=(24, 24))
        self.value = 100

class Boost(Collectible):
    def __init__(self, x, y):
        super().__init__(x, y, "gem", (255, 100, 0), size=(20, 20)) # Usar sprite de gema com cor diferente por enquanto
        self.value = 50
        self.boost_speed = 3
        self.duration = 60 # 1 segundo a 60 FPS
