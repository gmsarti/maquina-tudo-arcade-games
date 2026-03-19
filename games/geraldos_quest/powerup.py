import pygame
from .settings import POWERUP_SIZE, POWERUP_COLORS

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, pos, type):
        super().__init__()
        self.type = type # "rapid_fire", "speed", "shield"
        self.image = pygame.Surface((POWERUP_SIZE, POWERUP_SIZE), pygame.SRCALPHA)
        color = POWERUP_COLORS.get(type, (255, 255, 255))
        pygame.draw.circle(self.image, color, (POWERUP_SIZE // 2, POWERUP_SIZE // 2), POWERUP_SIZE // 2)
        # Add a small icon representation
        pygame.draw.circle(self.image, (255, 255, 255), (POWERUP_SIZE // 2, POWERUP_SIZE // 2), POWERUP_SIZE // 4)
        
        self.rect = self.image.get_rect(center=pos)
        
    def update(self):
        # Power-ups could float or just stay static
        pass
