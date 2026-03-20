# games/frogger/level.py
import pygame
import random
from .frog import Frog
from .obstacle import Vehicle, Log
from .settings import GRID_SIZE, COLS, ROWS, LANE_SPEEDS, INITIAL_LIVES, LEVEL_TIMER

class Level:
    def __init__(self):
        self.frog = Frog(COLS // 2, ROWS - 1)
        self.vehicles = pygame.sprite.Group()
        self.logs = pygame.sprite.Group()
        
        self.lives = INITIAL_LIVES
        self.score = 0
        self.timer = LEVEL_TIMER
        self.game_over = False
        self.won = False
        
        self._setup_lanes()

    def _setup_lanes(self):
        # Road Lanes: Rows 5, 6, 7
        for row in [5, 6, 7]:
            speed = LANE_SPEEDS[row]
            for col in range(0, COLS, 4): # Espaçamento de 4 tiles
                self.vehicles.add(Vehicle(col + random.random(), row, speed))
        
        # River Lanes: Rows 1, 2, 3
        for row in [1, 2, 3]:
            speed = LANE_SPEEDS[row]
            width = GRID_SIZE * (2 if row % 2 == 0 else 3)
            for col in range(0, COLS, 6): # Espaçamento de 6 tiles
                self.logs.add(Log(col + random.random(), row, speed, width))

    def update(self, dt):
        if self.game_over or self.won:
            return

        self.timer -= dt
        if self.timer <= 0:
            self._handle_death()
            return

        self.frog.update(dt)
        self.vehicles.update(dt)
        self.logs.update(dt)
        
        self.check_collisions()

    def check_collisions(self):
        # Colisão com carros (Sempre fatal)
        if pygame.sprite.spritecollide(self.frog, self.vehicles, False, pygame.sprite.collide_mask):
            self._handle_death()
            return

        # Lógica do Rio (Rows 1, 2, 3)
        if 1 <= self.frog.grid_y <= 3:
            on_platform = False
            collision = pygame.sprite.spritecollide(self.frog, self.logs, False)
            if collision:
                log = collision[0]
                on_platform = True
                self.frog.on_log = True
                self.frog.log_speed = log.speed
            
            if not on_platform and not self.frog.is_jumping:
                self._handle_death()
        else:
            self.frog.on_log = False

        # Colisão com as flores/objetivos (Row 0)
        if self.frog.grid_y == 0:
            self._handle_win()

        # Limites laterais (especialmente se estiver na tora)
        if self.frog.rect.left < 0 or self.frog.rect.right > COLS * GRID_SIZE:
             self._handle_death()

    def _handle_death(self):
        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
        else:
            self.frog.reset_position(COLS // 2, ROWS - 1)
            self.timer = LEVEL_TIMER

    def _handle_win(self):
        self.score += 100 + int(self.timer * 10)
        self.frog.reset_position(COLS // 2, ROWS - 1)
        self.timer = LEVEL_TIMER
        # Aqui poderíamos aumentar a dificuldade (velocidade)
        for v in self.vehicles:
            v.speed *= 1.1
        for l in self.logs:
            l.speed *= 1.1

    def draw(self, surface):
        # Background: Start and Median (Grass), Road (Gray), River (Blue), Goal (Gold-ish)
        for row in range(ROWS):
            rect = pygame.Rect(0, row * GRID_SIZE, COLS * GRID_SIZE, GRID_SIZE)
            color = (50, 50, 50) # Default Road
            if row == 8 or row == 4: color = (34, 139, 34) # Grass
            if 1 <= row <= 3: color = (0, 0, 100) # Deep Blue River
            if row == 0: color = (50, 100, 50) # Goal area
            pygame.draw.rect(surface, color, rect)

        # Entidades
        self.logs.draw(surface)
        self.vehicles.draw(surface)
        
        # Frog (Sempre por cima, exceto se eu quiser que ele 'entre' no carro, mas aqui ele morre)
        surface.blit(self.frog.image, self.frog.rect)
