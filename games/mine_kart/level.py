import pygame
from .settings import *
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from .kart import Kart
from .track import ChunkManager
from .obstacles import Obstacle
from .collectibles import Collectible

class MineKartLevel:
    def __init__(self):
        # Grupos de Sprites
        self.all_sprites = pygame.sprite.Group()
        self.tracks = pygame.sprite.Group()
        self.obstacles = pygame.sprite.Group()
        self.collectibles = pygame.sprite.Group()
        
        # Jogador
        self.kart = Kart(100, SCREEN_HEIGHT // 2)
        self.all_sprites.add(self.kart)
        
        # Gerenciador de Chunks
        self.chunk_manager = ChunkManager(self.tracks, self.obstacles, self.collectibles)
        
        # Estado do Jogo
        self.score = 0
        self.distance = 0
        self.lives = 3
        self.game_over = False
        
        # Power-ups
        self.speed_modifier = 0
        self.boost_timer = 0
        
        # Parallax Backgrounds
        skin = SaveManager.get("current_skin", "default")
        self.bg_layers = [
            {"image": AssetManager.get_image(f"skins/{skin}/mine_kart/bg/bg_far.png"), "speed": 0.1, "offset": 0},
            {"image": AssetManager.get_image(f"skins/{skin}/mine_kart/bg/bg_mid.png"), "speed": 0.3, "offset": 0},
            {"image": AssetManager.get_image(f"skins/{skin}/mine_kart/bg/bg_near.png"), "speed": 0.6, "offset": 0},
        ]
        
        # Fallback para cores se as imagens falharem
        self.bg_colors = [(30, 30, 40), (40, 40, 50), (50, 50, 60)]

    def update(self):
        if self.game_over:
            return

        # Atualizar Power-ups
        if self.boost_timer > 0:
            self.boost_timer -= 1
            if self.boost_timer == 0:
                self.speed_modifier = 0

        # Velocidade atual
        current_scroll = SCROLL_SPEED + self.speed_modifier
        self.distance += current_scroll

        # Atualizar Fundo (Parallax)
        for layer in self.bg_layers:
            layer["offset"] = (layer["offset"] - current_scroll * layer["speed"]) % SCREEN_WIDTH

        # Atualizar Entidades (Precisamos passar a velocidade atual se quisermos dinâmica)
        # Mas para simplificar, vamos travar o scroll das entidades no SCROLL_SPEED global
        # ou atualizar as entidades para usar uma velocidade variável.
        # Vamos atualizar TrackSegment, Obstacle e Collectible para usar current_scroll.
        
        # ATENÇÃO: Para este MVP, as entidades continuam usando SCROLL_SPEED.
        # Para um efeito real de boost, elas deveriam usar `current_scroll`.
        self.chunk_manager.update()
        self.tracks.update()
        self.obstacles.update()
        self.collectibles.update()
        self.kart.update()
        
        # Verificações de Colisão
        self.check_collisions()
        
        # Verificar Morte por Queda
        if self.kart.rect.top > SCREEN_HEIGHT:
            self.take_damage()

    def check_collisions(self):
        # 1. Colisão com Trilhos (Grounding + Tunneling Prevention)
        self.kart.is_grounded = False
        
        # Pega a posição Y anterior antes da aplicação da gravidade neste frame (aproximadamente)
        # Uma forma melhor é salvar a posição anterior no Kart, mas vamos simplificar aqui.
        prev_bottom = self.kart.rect.bottom - self.kart.velocity_y
        
        for track in self.tracks:
            if self.kart.rect.colliderect(track.rect):
                # Detecção de solo: vindo de cima ou já no chão
                # Se a velocidade for positiva (caindo) e o fundo estiver perto do topo
                is_falling = self.kart.velocity_y >= 0
                was_above = prev_bottom <= track.rect.top + 20
                
                if is_falling and was_above:
                    self.kart.rect.bottom = track.rect.top
                    self.kart.y = float(self.kart.rect.y)
                    self.kart.velocity_y = 0
                    self.kart.is_grounded = True
                    self.kart.is_jumping = False
                    self.kart.coyote_timer = 0 # Resetar se voltou pro chão

                # Colisão frontal com a lateral do trilho (parede)
                if self.kart.rect.right > track.rect.left and prev_bottom > track.rect.top + 5:
                     # Se bater de frente em um degrau alto
                     if self.kart.rect.centerx < track.rect.left:
                        self.take_damage()

        # Se não estiver no chão e não estiver pulando, e o coyote timer não estiver rodando
        if not self.kart.is_grounded and not self.kart.is_jumping and self.kart.velocity_y > 0:
             if self.kart.coyote_timer == 0:
                 self.kart.coyote_timer = COYOTE_TIME

        # 2. Colisão com Obstáculos
        if pygame.sprite.spritecollide(self.kart, self.obstacles, True, pygame.sprite.collide_mask):
            self.take_damage()

        # 3. Colisão com Coletáveis
        hits = pygame.sprite.spritecollide(self.kart, self.collectibles, True, pygame.sprite.collide_mask)
        for item in hits:
            self.score += item.value
            from .collectibles import Boost
            if isinstance(item, Boost):
                self.speed_modifier = item.boost_speed
                self.boost_timer = item.duration

    def take_damage(self):
        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
        else:
            # Resetar posição do kart
            self.kart.reset_physics(100, SCREEN_HEIGHT // 2)

    def draw(self, screen):
        # 1. Desenhar Fundo Parallax
        for i, layer in enumerate(self.bg_layers):
            if layer["image"]:
                # Desenha imagem repetida
                screen.blit(layer["image"], (layer["offset"], 0))
                screen.blit(layer["image"], (layer["offset"] - SCREEN_WIDTH, 0))
            else:
                pygame.draw.rect(screen, self.bg_colors[i], (layer["offset"], 0, SCREEN_WIDTH, SCREEN_HEIGHT))
                pygame.draw.rect(screen, self.bg_colors[i], (layer["offset"] - SCREEN_WIDTH, 0, SCREEN_WIDTH, SCREEN_HEIGHT))

        # 2. Desenhar Entidades
        self.tracks.draw(screen)
        self.collectibles.draw(screen)
        self.obstacles.draw(screen)
        self.kart.draw(screen)
        
        # 3. HUD
        self.draw_hud(screen)

    def draw_hud(self, screen):
        from core.asset_manager import AssetManager
        font = AssetManager.get_font(None, 24)
        score_surf = font.render(f"Score: {self.score}", True, (255, 255, 255))
        dist_surf = font.render(f"Dist: {int(self.distance // 100)}m", True, (255, 255, 255))
        lives_surf = font.render(f"Lives: {self.lives}", True, (255, 255, 255))
        screen.blit(score_surf, (20, 20))
        screen.blit(dist_surf, (20, 50))
        screen.blit(lives_surf, (20, 80))
        
        if self.game_over:
            go_font = pygame.font.SysFont("Arial", 64)
            go_surf = go_font.render("GAME OVER", True, (255, 0, 0))
            go_rect = go_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(go_surf, go_rect)
            
            hint_font = AssetManager.get_font(None, 24)
            hint_surf = hint_font.render("Press SPACE to Restart | ESC to Menu", True, (255, 255, 255))
            hint_rect = hint_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
            screen.blit(hint_surf, hint_rect)
