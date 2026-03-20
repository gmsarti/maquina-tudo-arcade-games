import pygame
from core.scene_manager import Scene
from core.save_manager import SaveManager
from core.asset_manager import AssetManager
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_TEXT, COLOR_ACCENT
from .level import Level

class GeraldoScene(Scene):
    def __init__(self):
        super().__init__()
        self.level = Level()
        self.high_score = SaveManager.get("high_scores", {}).get("geraldos_quest", 0)
        self.font_ui = AssetManager.get_font(None, 24)
        self.font_msg = AssetManager.get_font(None, 48)
        
        skin = SaveManager.get("current_skin", "default")
        self.floor_tile = AssetManager.get_image(f"skins/{skin}/geraldos_quest/floor_tile.png")
        
    def process_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if not self.level.active:
                        self.level.active = True
                        # Começa a música ao iniciar o jogo
                        skin = SaveManager.get("current_skin", "default")
                        bgm_path = f"assets/skins/{skin}/geraldos_quest/bgm_geraldo.ogg"
                        if pygame.mixer.music.get_busy():
                            pygame.mixer.music.stop()
                        pygame.mixer.music.load(bgm_path)
                        pygame.mixer.music.play(-1)
                    elif self.level.game_over:
                        # Restart
                        self.level = Level()
                        self.level.active = True
                        pygame.mixer.music.play(-1)
                
                if event.key == pygame.K_ESCAPE:
                    from scenes.game_selector import GameSelector
                    self.switch_to_scene(GameSelector(), use_transition=True)

    def update(self):
        self.level.update()
        
        if self.level.game_over:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()
            # Update High Score
            if self.level.score > self.high_score:
                self.high_score = self.level.score
                scores = SaveManager.get("high_scores", {})
                scores["geraldos_quest"] = self.high_score
                SaveManager.set("high_scores", scores)
                SaveManager.save()

    def draw(self, surface):
        # Fundo: tile do chão preenchendo toda a tela
        if self.floor_tile:
            tile_w = self.floor_tile.get_width()
            tile_h = self.floor_tile.get_height()
            for x in range(0, SCREEN_WIDTH, tile_w):
                for y in range(0, SCREEN_HEIGHT, tile_h):
                    surface.blit(self.floor_tile, (x, y))
        else:
            surface.fill((10, 10, 15))
        
        self.level.draw(surface)
        
        # UI Header
        score_surf = self.font_ui.render(f"Score: {self.level.score}", True, COLOR_TEXT)
        surface.blit(score_surf, (20, 20))
        
        hs_surf = self.font_ui.render(f"Best: {self.high_score}", True, (255, 200, 0))
        surface.blit(hs_surf, (SCREEN_WIDTH - hs_surf.get_width() - 20, 20))
        
        # State Messages
        if not self.level.active:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            surface.blit(overlay, (0, 0))
            
            msg_surf = self.font_msg.render("GERALDO'S QUEST", True, COLOR_ACCENT)
            msg_rect = msg_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
            surface.blit(msg_surf, msg_rect)
            
            hint_surf = self.font_ui.render("WASD to Move | Arrows to Shoot | ENTER to Start", True, COLOR_TEXT)
            hint_rect = hint_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30))
            surface.blit(hint_surf, hint_rect)
            
        if self.level.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((100, 0, 0, 150))
            surface.blit(overlay, (0, 0))
            
            msg_surf = self.font_msg.render("GAME OVER", True, (255, 50, 50))
            msg_rect = msg_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
            surface.blit(msg_surf, msg_rect)
            
            sub_surf = self.font_ui.render(f"Final Score: {self.level.score}", True, COLOR_TEXT)
            sub_rect = sub_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
            surface.blit(sub_surf, sub_rect)
            
            hint_surf = self.font_ui.render("Press ENTER to Restart | ESC to Quit", True, (200, 200, 200))
            hint_rect = hint_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
            surface.blit(hint_surf, hint_rect)
