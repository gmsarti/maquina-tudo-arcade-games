import pygame
import random
from .settings import ENEMY_SIZE, ENEMY_COLOR, ENEMY_SPEED_MIN, ENEMY_SPEED_MAX
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

# Mapa de tipo de inimigo → asset e tamanho real
_ENEMY_TYPES = [
    {"asset": "enemy_orc.png",  "size": 32, "weight": 6},
    {"asset": "enemy_bat.png",  "size": 24, "weight": 3},
    {"asset": "enemy_ogre.png", "size": 48, "weight": 1},
]

class Enemy(pygame.sprite.Sprite):
    def __init__(self, player):
        super().__init__()
        self.player = player

        skin = SaveManager.get("current_skin", "default")
        base = f"skins/{skin}/geraldos_quest"

        # Escolhe tipo de inimigo aleatoriamente com pesos
        weights  = [t["weight"] for t in _ENEMY_TYPES]
        enemy_type = random.choices(_ENEMY_TYPES, weights=weights, k=1)[0]

        size = enemy_type["size"]
        asset_img = AssetManager.get_image(f"{base}/{enemy_type['asset']}", use_alpha=True)

        if asset_img is not None:
            # Redimensiona para o tamanho definido no tipo (garante consistência de hitbox)
            self.image = pygame.transform.scale(asset_img, (size, size))
        else:
            # Fallback: losango placeholder original
            self.image = pygame.Surface((ENEMY_SIZE, ENEMY_SIZE), pygame.SRCALPHA)
            pygame.draw.polygon(self.image, ENEMY_COLOR, [
                (ENEMY_SIZE // 2, 0),
                (ENEMY_SIZE, ENEMY_SIZE // 2),
                (ENEMY_SIZE // 2, ENEMY_SIZE),
                (0, ENEMY_SIZE // 2)
            ])
            size = ENEMY_SIZE

        # Spawn fora da tela em um dos 4 lados
        side = random.choice(['top', 'bottom', 'left', 'right'])
        if side == 'top':
            x, y = random.randint(0, SCREEN_WIDTH), -size
        elif side == 'bottom':
            x, y = random.randint(0, SCREEN_WIDTH), SCREEN_HEIGHT + size
        elif side == 'left':
            x, y = -size, random.randint(0, SCREEN_HEIGHT)
        else:
            x, y = SCREEN_WIDTH + size, random.randint(0, SCREEN_HEIGHT)

        self.rect  = self.image.get_rect(center=(x, y))
        self.pos   = pygame.Vector2(x, y)
        self.speed = random.uniform(ENEMY_SPEED_MIN, ENEMY_SPEED_MAX)

    def update(self):
        # Move em direção ao jogador
        player_pos = pygame.Vector2(self.player.rect.center)
        direction  = player_pos - self.pos
        if direction.length() > 0:
            direction = direction.normalize()

        self.pos += direction * self.speed
        self.rect.center = (int(self.pos.x), int(self.pos.y))
