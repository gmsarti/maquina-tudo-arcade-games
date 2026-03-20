import pygame
import math
from .settings import BULLET_SPEED, BULLET_SIZE, BULLET_COLOR
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, direction):
        super().__init__()
        
        skin = SaveManager.get("current_skin", "default")
        asset_node = f"skins/{skin}/geraldos_quest/bullet_normal.png"
        self.image = AssetManager.get_image(asset_node, use_alpha=True)
        
        if self.image:
            # Rotaciona para a direção do tiro
            angle = math.degrees(math.atan2(-direction.y, direction.x))
            self.image = pygame.transform.rotate(self.image, angle)
        else:
            self.image = pygame.Surface((BULLET_SIZE, BULLET_SIZE), pygame.SRCALPHA)
            pygame.draw.circle(self.image, BULLET_COLOR, (BULLET_SIZE // 2, BULLET_SIZE // 2), BULLET_SIZE // 2)
        
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.Vector2(pos)
        self.direction = direction.normalize() if direction.length() > 0 else pygame.Vector2(1, 0)
        
    def update(self):
        self.pos += self.direction * BULLET_SPEED
        self.rect.center = (int(self.pos.x), int(self.pos.y))
        
        # Kill if off screen
        if not (0 <= self.pos.x <= SCREEN_WIDTH and 0 <= self.pos.y <= SCREEN_HEIGHT):
            self.kill()
