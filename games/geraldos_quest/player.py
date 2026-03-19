import pygame
import math
from .settings import PLAYER_SPEED, PLAYER_SIZE, PLAYER_COLOR, BULLET_COOLDOWN
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE), pygame.SRCALPHA)
        pygame.draw.rect(self.image, PLAYER_COLOR, (0, 0, PLAYER_SIZE, PLAYER_SIZE))
        # Draw a "front" indicator
        pygame.draw.rect(self.image, (255, 255, 255), (PLAYER_SIZE - 8, PLAYER_SIZE // 2 - 4, 8, 8))
        
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.pos = pygame.Vector2(self.rect.center)
        self.direction = pygame.Vector2(0, 0)
        self.last_shot_time = 0
        self.rapid_fire = False
        self.speed_boost = False
        self.shielded = False
        
    def get_input(self):
        keys = pygame.key.get_pressed()
        
        # Movement (WASD)
        move_dir = pygame.Vector2(0, 0)
        if keys[pygame.K_w]: move_dir.y -= 1
        if keys[pygame.K_s]: move_dir.y += 1
        if keys[pygame.K_a]: move_dir.x -= 1
        if keys[pygame.K_d]: move_dir.x += 1
        
        if move_dir.length() > 0:
            move_dir = move_dir.normalize()
        
        # Shooting orientation (Arrow Keys)
        shoot_dir = pygame.Vector2(0, 0)
        if keys[pygame.K_UP]: shoot_dir.y -= 1
        if keys[pygame.K_DOWN]: shoot_dir.y += 1
        if keys[pygame.K_LEFT]: shoot_dir.x -= 1
        if keys[pygame.K_RIGHT]: shoot_dir.x += 1
        
        return move_dir, shoot_dir

    def update(self):
        move_dir, shoot_dir = self.get_input()
        
        # Apply movement
        speed = PLAYER_SPEED * 1.5 if self.speed_boost else PLAYER_SPEED
        self.pos += move_dir * speed
        
        # Boundary check
        self.pos.x = max(PLAYER_SIZE // 2, min(SCREEN_WIDTH - PLAYER_SIZE // 2, self.pos.x))
        self.pos.y = max(PLAYER_SIZE // 2, min(SCREEN_HEIGHT - PLAYER_SIZE // 2, self.pos.y))
        
        self.rect.center = (int(self.pos.x), int(self.pos.y))
        
        # Orientation (look towards shoot direction or move direction)
        target_dir = shoot_dir if shoot_dir.length() > 0 else move_dir
        if target_dir.length() > 0:
            angle = math.degrees(math.atan2(-target_dir.y, target_dir.x))
            # In a real game, we'd rotate the sprite or change the animation frame
            # For now, we'll just keep the rect as is.
            pass

    def can_shoot(self):
        current_time = pygame.time.get_ticks()
        cooldown = BULLET_COOLDOWN // 2 if self.rapid_fire else BULLET_COOLDOWN
        if current_time - self.last_shot_time > cooldown:
            self.last_shot_time = current_time
            return True
        return False
