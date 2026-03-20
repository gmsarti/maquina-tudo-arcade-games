# games/frogger/scene.py
import pygame
from core.scene_manager import Scene
from core.save_manager import SaveManager
from core.asset_manager import AssetManager
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_TEXT, COLOR_ACCENT
from .level import Level

class FroggerScene(Scene):
    def __init__(self):
        super().__init__()
        self.level = Level()
        self.high_score = SaveManager.get("high_scores", {}).get("frogger", 0)
        self.font_ui = AssetManager.get_font(None, 24)
        self.font_msg = AssetManager.get_font(None, 48)
        
    def process_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if not self.level.game_over and not self.level.won:
                    if event.key == pygame.K_UP:
                        self.level.frog.move(0, -1)
                    elif event.key == pygame.K_DOWN:
                        self.level.frog.move(0, 1)
                    elif event.key == pygame.K_LEFT:
                        self.level.frog.move(-1, 0)
                    elif event.key == pygame.K_RIGHT:
                        self.level.frog.move(1, 0)
                
                if event.key == pygame.K_RETURN:
                    if self.level.game_over or self.level.won:
                        # Restart
                        self.level = Level()
                
                if event.key == pygame.K_ESCAPE:
                    from scenes.game_selector import GameSelector
                    self.switch_to_scene(GameSelector(), use_transition=True)

    def update(self):
        # Usando dt fixo de 1/60 pois o motor roda a 60 FPS
        dt = 1/60
        self.level.update(dt)
        
        if self.level.game_over or self.level.won:
            # Atualiza High Score
            if self.level.score > self.high_score:
                self.high_score = self.level.score
                scores = SaveManager.get("high_scores", {})
                scores["frogger"] = self.high_score
                SaveManager.set("high_scores", scores)
                SaveManager.save()

    def draw(self, surface):
        surface.fill((0, 0, 0))
        self.level.draw(surface)
        
        # UI Header
        score_surf = self.font_ui.render(f"Score: {self.level.score}", True, COLOR_TEXT)
        surface.blit(score_surf, (20, 10))
        
        lives_surf = self.font_ui.render(f"Lives: {self.level.lives}", True, (255, 100, 100))
        # Note: I noticed I used self.level.lives correctly in level.py, but just in case
        surface.blit(lives_surf, (SCREEN_WIDTH // 2 - lives_surf.get_width() // 2, 10))
        
        timer_surf = self.font_ui.render(f"Time: {int(self.level.timer)}", True, (255, 255, 100))
        surface.blit(timer_surf, (SCREEN_WIDTH - timer_surf.get_width() - 20, 10))

        # State Messages
        if self.level.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((100, 0, 0, 150))
            surface.blit(overlay, (0, 0))
            
            msg_surf = self.font_msg.render("GAME OVER", True, (255, 50, 50))
            msg_rect = msg_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            surface.blit(msg_surf, msg_rect)
            
            hint_surf = self.font_ui.render("Press ENTER to Restart | ESC to Quit", True, COLOR_TEXT)
            hint_rect = hint_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
            surface.blit(hint_surf, hint_rect)
