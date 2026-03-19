import pygame
from .settings import GRAVITY, FLAP_POWER, MAX_FALL_SPEED, BIRD_X_POS
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        # Tenta carregar imagem via AssetManager
        skin = SaveManager.get("current_skin", "default")
        self.image = AssetManager.get_image(f"skins/{skin}/flappy/bird_mid.png", use_alpha=True)
        
        if self.image is None:
            # Placeholder se não houver asset
            self.image = pygame.Surface((34, 24))
            self.image.fill((255, 200, 0))
            
        self.rect = self.image.get_rect(center=(BIRD_X_POS, 180))
        self.direction = 0
        self.velocity = 0
        
    def flap(self):
        self.velocity = FLAP_POWER
        
    def update(self):
        # Aplica gravidade
        self.velocity += GRAVITY
        if self.velocity > MAX_FALL_SPEED:
            self.velocity = MAX_FALL_SPEED
            
        self.rect.y += int(self.velocity)
        
        # Rotação visual baseada na velocidade (opcional, mas recomendado no TAD)
        # self.rotate() 
        
    def draw(self, surface):
        surface.blit(self.image, self.rect)
