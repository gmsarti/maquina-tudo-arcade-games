import pygame
from .settings import GRAVITY, FLAP_POWER, MAX_FALL_SPEED, BIRD_X_POS
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        skin = SaveManager.get("current_skin", "default")
        base = f"skins/{skin}/flappy"
        
        # Carrega 3 frames de animação
        self.images = {
            "up":   AssetManager.get_image(f"{base}/bird_up.png",   use_alpha=True),
            "mid":  AssetManager.get_image(f"{base}/bird_mid.png",  use_alpha=True),
            "down": AssetManager.get_image(f"{base}/bird_down.png", use_alpha=True)
        }
        
        self.sfx_flap = AssetManager.get_sound(f"{base}/sfx_flap.ogg")
        
        self.image = self.images["mid"]
        if self.image is None:
            self.image = pygame.Surface((34, 24))
            self.image.fill((255, 200, 0))
            
        self.rect = self.image.get_rect(center=(BIRD_X_POS, 180))
        self.velocity = 0
        
    def flap(self):
        self.velocity = FLAP_POWER
        if self.sfx_flap: self.sfx_flap.play()
        
    def update(self):
        # Aplica gravidade
        self.velocity += GRAVITY
        if self.velocity > MAX_FALL_SPEED:
            self.velocity = MAX_FALL_SPEED
            
        self.rect.y += int(self.velocity)
        
        # Animação baseada na velocidade
        if self.images["up"] and self.images["mid"] and self.images["down"]:
            if self.velocity < -2:
                self.image = self.images["up"]
            elif self.velocity > 2:
                self.image = self.images["down"]
            else:
                self.image = self.images["mid"]
        
        # Rotação visual baseada na velocidade (opcional, mas recomendado no TAD)
        # self.rotate() 
        
    def draw(self, surface):
        surface.blit(self.image, self.rect)
