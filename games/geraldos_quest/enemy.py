import pygame
import random
from .settings import ENEMY_SIZE, ENEMY_COLOR, ENEMY_SPEED_MIN, ENEMY_SPEED_MAX
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Enemy(pygame.sprite.Sprite):
    def __init__(self, player):
        super().__init__()
        self.player = player
        self.image = pygame.Surface((ENEMY_SIZE, ENEMY_SIZE), pygame.SRCALPHA)
        # Draw a menacing diamond shape for enemies
        pygame.draw.polygon(self.image, ENEMY_COLOR, [
            (ENEMY_SIZE // 2, 0),
            (ENEMY_SIZE, ENEMY_SIZE // 2),
            (ENEMY_SIZE // 2, ENEMY_SIZE),
            (0, ENEMY_SIZE // 2)
        ])
        
        # Spawn outside screen
        side = random.choice(['top', 'bottom', 'left', 'right'])
        if side == 'top':
            x = random.randint(0, SCREEN_WIDTH)
            y = -ENEMY_SIZE
        elif side == 'bottom':
            x = random.randint(0, SCREEN_WIDTH)
            y = SCREEN_HEIGHT + ENEMY_SIZE
        elif side == 'left':
            x = -ENEMY_SIZE
            y = random.randint(0, SCREEN_HEIGHT)
        else:
            x = SCREEN_WIDTH + ENEMY_SIZE
            y = random.randint(0, SCREEN_HEIGHT)
            
        self.rect = self.image.get_rect(center=(x, y))
        self.pos = pygame.Vector2(x, y)
        self.speed = random.uniform(ENEMY_SPEED_MIN, ENEMY_SPEED_MAX)
        
    def update(self):
        # Move towards player
        player_pos = pygame.Vector2(self.player.rect.center)
        direction = (player_pos - self.pos)
        if direction.length() > 0:
            direction = direction.normalize()
            
        self.pos += direction * self.speed
        self.rect.center = (int(self.pos.x), int(self.pos.y))
