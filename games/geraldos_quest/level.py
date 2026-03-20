import pygame
import random
from .player import Player
from .enemy import Enemy
from .bullet import Bullet
from .powerup import PowerUp
from .settings import (
    SPAWN_RATE_START, SPAWN_RATE_MIN, SPAWN_DECREMENT, 
    POWERUP_DURATION, INITIAL_ENEMIES, WAVE_ENEMIES_INCREMENT
)
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from core.save_manager import SaveManager
from core.asset_manager import AssetManager

class Level:
    def __init__(self):
        self.player_group = pygame.sprite.GroupSingle(Player())
        self.enemy_group = pygame.sprite.Group()
        self.bullet_group = pygame.sprite.Group()
        self.powerup_group = pygame.sprite.Group()
        
        self.score = 0
        self.game_over = False
        self.active = False
        self.spawn_rate = SPAWN_RATE_START
        self.powerup_timers = {"rapid_fire": 0, "speed": 0, "shield": 0}
        
        skin = SaveManager.get("current_skin", "default")
        base = f"skins/{skin}/geraldos_quest"
        self.sfx_shoot = AssetManager.get_sound(f"{base}/sfx_shoot.ogg")
        self.sfx_enemy_hit = AssetManager.get_sound(f"{base}/sfx_enemy_hit.ogg")
        self.sfx_powerup = AssetManager.get_sound(f"{base}/sfx_powerup.ogg")
        self.sfx_death = AssetManager.get_sound(f"{base}/sfx_player_death.ogg")

        self.spawn_timer = pygame.time.get_ticks()
        
    def spawn_enemy(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.spawn_timer > self.spawn_rate:
            enemy = Enemy(self.player_group.sprite)
            self.enemy_group.add(enemy)
            self.spawn_timer = current_time
            # Slowly increase difficulty by reducing spawn rate
            self.spawn_rate = max(SPAWN_RATE_MIN, self.spawn_rate - SPAWN_DECREMENT)

    def check_collisions(self):
        player = self.player_group.sprite
        
        # Bullet vs Enemy
        hits = pygame.sprite.groupcollide(self.enemy_group, self.bullet_group, True, True)
        for hit in hits:
            if self.sfx_enemy_hit: self.sfx_enemy_hit.play()
            self.score += 10
            # Chance to drop powerup
            if random.random() < 0.1: # 10% chance
                types = ["rapid_fire", "speed", "shield"]
                self.powerup_group.add(PowerUp(hit.rect.center, random.choice(types)))
        
        # Player vs Enemy
        if not player.shielded:
            if pygame.sprite.spritecollide(player, self.enemy_group, False):
                if self.sfx_death: self.sfx_death.play()
                self.game_over = True
        else:
            # Shield destroys enemies on contact
            shield_hits = pygame.sprite.spritecollide(player, self.enemy_group, True)
            if shield_hits:
                self.score += 5 # Less points for shield ramming
        
        # Player vs PowerUp
        powerups_collected = pygame.sprite.spritecollide(player, self.powerup_group, True)
        for pu in powerups_collected:
            self.apply_powerup(pu.type)

    def apply_powerup(self, type):
        current_time = pygame.time.get_ticks()
        self.powerup_timers[type] = current_time + POWERUP_DURATION
        
        player = self.player_group.sprite
        if self.sfx_powerup: self.sfx_powerup.play()
        
        if type == "rapid_fire": player.rapid_fire = True
        elif type == "speed": player.speed_boost = True
        elif type == "shield": player.shielded = True

    def update_powerups(self):
        current_time = pygame.time.get_ticks()
        player = self.player_group.sprite
        
        for type, end_time in self.powerup_timers.items():
            if end_time > 0 and current_time > end_time:
                self.powerup_timers[type] = 0
                if type == "rapid_fire": player.rapid_fire = False
                elif type == "speed": player.speed_boost = False
                elif type == "shield": player.shielded = False

    def process_shooting(self):
        player = self.player_group.sprite
        _, shoot_dir = player.get_input()
        
        if shoot_dir.length() > 0 and player.can_shoot():
            if self.sfx_shoot: self.sfx_shoot.play()
            bullet = Bullet(player.rect.center, shoot_dir)
            self.bullet_group.add(bullet)

    def update(self):
        if not self.active or self.game_over:
            return
            
        self.player_group.update()
        self.enemy_group.update()
        self.bullet_group.update()
        self.powerup_group.update()
        
        self.process_shooting()
        self.spawn_enemy()
        self.check_collisions()
        self.update_powerups()

    def draw(self, surface):
        self.powerup_group.draw(surface)
        self.bullet_group.draw(surface)
        self.enemy_group.draw(surface)
        self.player_group.draw(surface)
        
        # Visual feedback for shield
        player = self.player_group.sprite
        if player.shielded:
            pygame.draw.circle(surface, (150, 150, 255), player.rect.center, player.rect.width // 2 + 5, 2)
