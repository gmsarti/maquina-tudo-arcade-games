# games/frogger/frog.py
import pygame
from .settings import GRID_SIZE, COLS, ROWS, STEP_TIME

class Frog(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((GRID_SIZE - 4, GRID_SIZE - 4))
        self.image.fill((0, 255, 0))  # Placeholder green
        self.rect = self.image.get_rect()
        
        # Posição na grade (0 a COLS-1, 0 a ROWS-1)
        self.grid_x = x
        self.grid_y = y
        
        # Posição real para animação
        self.pos = pygame.Vector2(x * GRID_SIZE + 2, y * GRID_SIZE + 2)
        self.target_pos = pygame.Vector2(self.pos)
        
        # Estado de animação
        self.is_jumping = False
        self.jump_timer = 0
        
        # Estado de jogo
        self.on_log = False
        self.log_speed = 0

    def update(self, dt):
        if self.is_jumping:
            self.jump_timer += dt
            t = min(self.jump_timer / STEP_TIME, 1.0)
            
            # Interpolação linear da posição
            self.pos = self.pos.lerp(self.target_pos, t)
            
            if t >= 1.0:
                self.is_jumping = False
                self.pos = pygame.Vector2(self.target_pos)
        elif self.on_log:
            # Segue a velocidade da tora se não estiver pulando
            self.pos.x += self.log_speed
            self.target_pos.x = self.pos.x
            # Atualiza a posição na grade baseada no centro se estiver na tora
            self.grid_x = int((self.pos.x + GRID_SIZE // 2) // GRID_SIZE)
        
        # Sincroniza o rect com a posição visual
        self.rect.topleft = (self.pos.x, self.pos.y)

    def move(self, dx, dy):
        if self.is_jumping:
            return

        new_x = self.grid_x + dx
        new_y = self.grid_y + dy

        # Verifica limites
        if 0 <= new_x < COLS and 0 <= new_y < ROWS:
            self.grid_x = new_x
            self.grid_y = new_y
            self.target_pos = pygame.Vector2(new_x * GRID_SIZE + 2, new_y * GRID_SIZE + 2)
            self.is_jumping = True
            self.jump_timer = 0
            self.on_log = False # Reseta ao pular

    def reset_position(self, x, y):
        self.grid_x = x
        self.grid_y = y
        self.pos = pygame.Vector2(x * GRID_SIZE + 2, y * GRID_SIZE + 2)
        self.target_pos = pygame.Vector2(self.pos)
        self.is_jumping = False
        self.on_log = False
