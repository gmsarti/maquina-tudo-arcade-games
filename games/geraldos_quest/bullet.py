import pygame
from .settings import BULLET_SPEED, BULLET_SIZE, BULLET_COLOR
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, direction):
        super().__init__()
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
