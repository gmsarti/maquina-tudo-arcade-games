import pygame
import random
from .bird import Bird
from .pipe import Pipe
from .settings import PIPE_FREQUENCY, PIPE_GAP, PIPE_MIN_HEIGHT, PIPE_MAX_HEIGHT
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from core.asset_manager import AssetManager
from core.save_manager import SaveManager

class Level:
    def __init__(self):
        self.bird_group = pygame.sprite.GroupSingle(Bird())
        self.pipe_group = pygame.sprite.Group()
        self.last_pipe_timer = pygame.time.get_ticks()
        self.score = 0
        self.game_over = False
        self.active = False
        
        skin = SaveManager.get("current_skin", "default")
        self.sfx_hit = AssetManager.get_sound(f"skins/{skin}/flappy/sfx_hit.ogg")
        self.sfx_point = AssetManager.get_sound(f"skins/{skin}/flappy/sfx_point.ogg")
        
    def spawn_pipes(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_pipe_timer > PIPE_FREQUENCY:
            # Posição central da lacuna
            center_y = random.randint(PIPE_MIN_HEIGHT + PIPE_GAP // 2, 
                                     SCREEN_HEIGHT - PIPE_MIN_HEIGHT - PIPE_GAP // 2)
            
            top_y = center_y - (PIPE_GAP // 2)
            bottom_y = center_y + (PIPE_GAP // 2)
            
            self.pipe_group.add(Pipe(SCREEN_WIDTH + 10, top_y, inverted=True))
            self.pipe_group.add(Pipe(SCREEN_WIDTH + 10, bottom_y, inverted=False))
            self.last_pipe_timer = current_time

    def check_collisions(self):
        bird = self.bird_group.sprite
        
        # Colisão com canos
        if pygame.sprite.spritecollide(bird, self.pipe_group, False):
            if not self.game_over and self.sfx_hit: self.sfx_hit.play()
            self.game_over = True
            
        # Colisão com limites da tela
        if bird.rect.top <= 0 or bird.rect.bottom >= SCREEN_HEIGHT:
            if not self.game_over and self.sfx_hit: self.sfx_hit.play()
            self.game_over = True

    def update_score(self):
        bird = self.bird_group.sprite
        for pipe in self.pipe_group:
            if not pipe.passed and pipe.rect.right < bird.rect.left:
                pipe.passed = True
                # Apenas um cano do par aumenta o score
                if not pipe.rect.top < 0: # Apenas o cano de baixo conta
                    self.score += 1
                    if self.sfx_point: self.sfx_point.play()

    def update(self):
        if not self.active or self.game_over:
            return
            
        self.bird_group.update()
        self.pipe_group.update()
        self.spawn_pipes()
        self.check_collisions()
        self.update_score()

    def draw(self, surface):
        self.pipe_group.draw(surface)
        self.bird_group.draw(surface)
        
        # UI Simples para score se não houver asset de fonte
        # (Futuramente usará o AssetManager)
