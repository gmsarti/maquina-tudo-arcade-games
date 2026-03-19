import pygame
from .settings import PIPE_SPEED
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, y, inverted=False):
        super().__init__()
        
        skin = SaveManager.get("current_skin", "default")
        # No assets guide diz pipe_top.png e pipe_bottom.png ou apenas pipe.png
        asset_name = "pipe_top.png" if inverted else "pipe_bottom.png"
        self.image = AssetManager.get_image(f"skins/{skin}/flappy/{asset_name}", use_alpha=True)
        
        if self.image is None:
            # Fallback para pipe.png ou placeholder
            self.image = AssetManager.get_image(f"skins/{skin}/flappy/pipe.png", use_alpha=True)
            if self.image:
                if inverted:
                    self.image = pygame.transform.flip(self.image, False, True)
            else:
                self.image = pygame.Surface((50, 400))
                self.image.fill((50, 200, 50))
                if inverted:
                    self.image.fill((40, 180, 40))

        if inverted:
            self.rect = self.image.get_rect(bottomleft=(x, y))
        else:
            self.rect = self.image.get_rect(topleft=(x, y))
            
        self.passed = False
        
    def update(self):
        self.rect.x -= PIPE_SPEED
        
        # Culling (RNF01)
        if self.rect.right < 0:
            self.kill()
