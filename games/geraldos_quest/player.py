import pygame
import math
from .settings import PLAYER_SPEED, PLAYER_SIZE, PLAYER_COLOR, BULLET_COOLDOWN
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        skin = SaveManager.get("current_skin", "default")
        base = f"skins/{skin}/geraldos_quest"

        # Carrega os 3 frames de animação
        self._frames = {
            "idle":  AssetManager.get_image(f"{base}/geraldo_idle.png",  use_alpha=True),
            "run_1": AssetManager.get_image(f"{base}/geraldo_run_1.png", use_alpha=True),
            "run_2": AssetManager.get_image(f"{base}/geraldo_run_2.png", use_alpha=True),
        }

        # Fallback: shape placeholder original
        self._placeholder = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE), pygame.SRCALPHA)
        pygame.draw.rect(self._placeholder, PLAYER_COLOR, (0, 0, PLAYER_SIZE, PLAYER_SIZE))
        pygame.draw.rect(self._placeholder, (255, 255, 255), (PLAYER_SIZE - 8, PLAYER_SIZE // 2 - 4, 8, 8))

        self._use_assets = all(v is not None for v in self._frames.values())

        # Frame de animação
        self._anim_timer = 0
        self._anim_step  = 0   # 0=idle, 1=run_1, 2=run_2
        self._ANIM_SPEED = 150  # ms por frame de corrida
        self._angle = 0.0      # ângulo atual de rotação (graus)

        self.image = self._get_rotated_frame()
        self.rect  = self.image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.pos   = pygame.Vector2(self.rect.center)

        self.last_shot_time = 0
        self.rapid_fire  = False
        self.speed_boost = False
        self.shielded    = False

    # ── helpers ────────────────────────────────────────────────────────────────

    def _base_frame(self) -> pygame.Surface:
        """Retorna o frame base sem rotação."""
        if not self._use_assets:
            return self._placeholder
        keys = ["idle", "run_1", "run_2"]
        return self._frames[keys[self._anim_step]]

    def _get_rotated_frame(self) -> pygame.Surface:
        """Aplica rotação ao frame base."""
        base = self._base_frame()
        if self._angle == 0.0:
            return base
        return pygame.transform.rotate(base, self._angle)

    def _advance_anim(self, is_moving: bool):
        """Avança o ciclo de animação de corrida."""
        now = pygame.time.get_ticks()
        if is_moving:
            if now - self._anim_timer > self._ANIM_SPEED:
                self._anim_step = 1 if self._anim_step != 1 else 2
                self._anim_timer = now
        else:
            self._anim_step = 0

    # ── input ──────────────────────────────────────────────────────────────────

    def get_input(self):
        keys = pygame.key.get_pressed()

        move_dir = pygame.Vector2(0, 0)
        if keys[pygame.K_w]: move_dir.y -= 1
        if keys[pygame.K_s]: move_dir.y += 1
        if keys[pygame.K_a]: move_dir.x -= 1
        if keys[pygame.K_d]: move_dir.x += 1
        if move_dir.length() > 0:
            move_dir = move_dir.normalize()

        shoot_dir = pygame.Vector2(0, 0)
        if keys[pygame.K_UP]:    shoot_dir.y -= 1
        if keys[pygame.K_DOWN]:  shoot_dir.y += 1
        if keys[pygame.K_LEFT]:  shoot_dir.x -= 1
        if keys[pygame.K_RIGHT]: shoot_dir.x += 1

        return move_dir, shoot_dir

    # ── update ─────────────────────────────────────────────────────────────────

    def update(self):
        move_dir, shoot_dir = self.get_input()
        is_moving = move_dir.length() > 0

        # Movimento
        speed = PLAYER_SPEED * 1.5 if self.speed_boost else PLAYER_SPEED
        self.pos += move_dir * speed
        self.pos.x = max(PLAYER_SIZE // 2, min(SCREEN_WIDTH  - PLAYER_SIZE // 2, self.pos.x))
        self.pos.y = max(PLAYER_SIZE // 2, min(SCREEN_HEIGHT - PLAYER_SIZE // 2, self.pos.y))

        # Orientação: mira tem prioridade, senão usa direção de movimento
        target_dir = shoot_dir if shoot_dir.length() > 0 else move_dir
        if target_dir.length() > 0:
            # atan2 devolve ângulo em relação ao eixo X positivo (direita)
            # pygame.transform.rotate gira no sentido anti-horário
            self._angle = math.degrees(math.atan2(-target_dir.y, target_dir.x))

        # Animação
        self._advance_anim(is_moving)

        # Atualiza imagem com rotação
        center = self.rect.center
        self.image = self._get_rotated_frame()
        self.rect  = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    # ── shoot cooldown ─────────────────────────────────────────────────────────

    def can_shoot(self):
        current_time = pygame.time.get_ticks()
        cooldown = BULLET_COOLDOWN // 2 if self.rapid_fire else BULLET_COOLDOWN
        if current_time - self.last_shot_time > cooldown:
            self.last_shot_time = current_time
            return True
        return False
