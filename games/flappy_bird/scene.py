import pygame
from core.scene_manager import Scene
from core.save_manager import SaveManager
from core.asset_manager import AssetManager
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_TEXT
from .level import Level

class FlappyScene(Scene):
    def __init__(self):
        super().__init__()
        self.level = Level()
        self.high_score = SaveManager.get("high_scores", {}).get("flappy_bird", 0)
        
        skin = SaveManager.get("current_skin", "default")
        self.bg = AssetManager.get_image(f"skins/{skin}/flappy/bg_sky.png")
        if self.bg:
            self.bg = pygame.transform.scale(self.bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.ground = AssetManager.get_image(f"skins/{skin}/flappy/ground.png")
        self.ground_x = 0
        
    def process_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if not self.level.active:
                        self.level.active = True
                    
                    if not self.level.game_over:
                        self.level.bird_group.sprite.flap()
                    else:
                        # Restart
                        self.level = Level()
                
                if event.key == pygame.K_RETURN and self.level.game_over:
                    # Restart via Enter
                    self.level = Level()
                
                if event.key == pygame.K_ESCAPE:
                    from scenes.game_selector import GameSelector
                    self.switch_to_scene(GameSelector(), use_transition=True)

    def update(self):
        self.level.update()
        
        if self.level.active and not self.level.game_over:
            from .settings import PIPE_SPEED
            self.ground_x -= PIPE_SPEED
            if self.ground_x <= -SCREEN_WIDTH:
                self.ground_x = 0
        
        if self.level.game_over:
            # Atualiza High Score
            if self.level.score > self.high_score:
                self.high_score = self.level.score
                scores = SaveManager.get("high_scores", {})
                scores["flappy_bird"] = self.high_score
                SaveManager.set("high_scores", scores)
                SaveManager.save()

    def draw(self, surface):
        # Fundo
        if self.bg:
            surface.blit(self.bg, (0, 0))
        else:
            surface.fill((15, 15, 20))
        
        self.level.draw(surface)
        
        # Chão
        if self.ground:
            surface.blit(self.ground, (self.ground_x, SCREEN_HEIGHT - self.ground.get_height()))
            surface.blit(self.ground, (self.ground_x + SCREEN_WIDTH, SCREEN_HEIGHT - self.ground.get_height()))
        
        # Pontuação
        font = AssetManager.get_font(None, 48)
        score_surf = font.render(str(self.level.score), True, COLOR_TEXT)
        score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, 50))
        surface.blit(score_surf, score_rect)
        
        # Mensagens de Estado
        if not self.level.active:
            msg_font = AssetManager.get_font(None, 32)
            msg_surf = msg_font.render("Press SPACE to Flap", True, COLOR_TEXT)
            msg_rect = msg_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            surface.blit(msg_surf, msg_rect)
            
        if self.level.game_over:
            msg_font = AssetManager.get_font(None, 64)
            msg_surf = msg_font.render("GAME OVER", True, (255, 50, 50))
            msg_rect = msg_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            surface.blit(msg_surf, msg_rect)
            
            sub_font = AssetManager.get_font(None, 24)
            sub_surf = sub_font.render("Press ENTER to Restart | ESC to Menu", True, COLOR_TEXT)
            sub_rect = sub_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
            surface.blit(sub_surf, sub_rect)
            
            # High Score Display
            hs_surf = sub_font.render(f"Best: {self.high_score}", True, (255, 200, 0))
            hs_rect = hs_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 90))
            surface.blit(hs_surf, hs_rect)
