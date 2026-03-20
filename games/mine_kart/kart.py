import pygame
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from .settings import *

class Kart(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        skin = SaveManager.get("current_skin", "default")
        self.image = AssetManager.get_image(f"skins/{skin}/mine_kart/sprites/kart.png", use_alpha=True)
        if self.image:
            self.image = pygame.transform.scale(self.image, (KART_WIDTH, KART_HEIGHT))
        else:
            self.image = pygame.Surface((KART_WIDTH, KART_HEIGHT))
            self.image.fill(COLOR_KART)
        
        self.rect = self.image.get_rect()
        self.reset_physics(x, y)
        
        # Mascaras para colisão fina
        self.mask = pygame.mask.from_surface(self.image)

    def reset_physics(self, x, y):
        self.rect.topleft = (x, y)
        self.y = float(y)
        self.velocity_y = 0
        self.is_grounded = False
        self.is_jumping = False
        self.jump_hold_timer = 0
        self.coyote_timer = 0
        self.jump_buffer_timer = 0

    def apply_gravity(self):
        # Se estiver no ar e o timer de pulo ativo, gravidade reduzida
        current_gravity = GRAVITY
        if self.is_jumping and self.jump_hold_timer > 0:
            current_gravity = JUMP_HOLD_GRAVITY
            self.jump_hold_timer -= 1
        
        self.velocity_y += current_gravity
        self.y += self.velocity_y
        self.rect.y = int(self.y)

    def jump(self):
        # Permitir pulo se estiver no chão OU no tempo de coyote
        if self.is_grounded or self.coyote_timer > 0:
            self.velocity_y = JUMP_FORCE
            self.is_grounded = False
            self.is_jumping = True
            self.jump_hold_timer = JUMP_HOLD_TIME
            self.coyote_timer = 0
        else:
            # Senão, armazenar o pulo no buffer se ainda não estiver pulando
            self.jump_buffer_timer = JUMP_BUFFER_TIME

    def cancel_jump(self):
        # Para o "boost" de gravidade reduzida ao soltar o botão
        self.is_jumping = False
        self.jump_hold_timer = 0

    def update(self):
        # Decrementar timers de buffer
        if self.coyote_timer > 0:
            self.coyote_timer -= 1
        if self.jump_buffer_timer > 0:
            self.jump_buffer_timer -= 1

        self.apply_gravity()
        
        # Se saiu do chão sem pular, inicia coyote timer
        # (Isso é atualizado pelo Level após check_collisions)
        
        # Tentar pular se houver buffer e estiver no chão
        if self.is_grounded and self.jump_buffer_timer > 0:
            self.jump()
            self.jump_buffer_timer = 0

        # Limites da tela
        if self.rect.top < 0:
            self.rect.top = 0
            self.y = 0.0
            self.velocity_y = 0

    def draw(self, screen):
        screen.blit(self.image, self.rect)
