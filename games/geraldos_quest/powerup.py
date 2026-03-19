import pygame
from .settings import POWERUP_SIZE, POWERUP_COLORS
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

# Mapa de tipo → nome do asset
_POWERUP_ASSETS = {
    "rapid_fire": "powerup_rapid_fire.png",
    "speed":      "powerup_speed.png",
    "shield":     "powerup_shield.png",
}

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, pos, type):
        super().__init__()
        self.type = type  # "rapid_fire", "speed", "shield"

        skin = SaveManager.get("current_skin", "default")
        base = f"skins/{skin}/geraldos_quest"

        asset_name = _POWERUP_ASSETS.get(type)
        asset_img  = AssetManager.get_image(f"{base}/{asset_name}", use_alpha=True) if asset_name else None

        if asset_img is not None:
            self.image = pygame.transform.scale(asset_img, (POWERUP_SIZE, POWERUP_SIZE))
        else:
            # Fallback: círculo colorido original
            self.image = pygame.Surface((POWERUP_SIZE, POWERUP_SIZE), pygame.SRCALPHA)
            color = POWERUP_COLORS.get(type, (255, 255, 255))
            pygame.draw.circle(self.image, color, (POWERUP_SIZE // 2, POWERUP_SIZE // 2), POWERUP_SIZE // 2)
            pygame.draw.circle(self.image, (255, 255, 255), (POWERUP_SIZE // 2, POWERUP_SIZE // 2), POWERUP_SIZE // 4)

        self.rect = self.image.get_rect(center=pos)

    def update(self):
        pass
