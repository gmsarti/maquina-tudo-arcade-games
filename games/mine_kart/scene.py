import pygame
from core.scene_manager import Scene
from .level import MineKartLevel

class MineKartScene(Scene):
    def __init__(self):
        super().__init__()
        from core.save_manager import SaveManager
        self.level = MineKartLevel()
        self.high_score = SaveManager.get("high_scores", {}).get("mine_kart", 0)
        self.score_recorded = False

    def process_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.level.game_over:
                        self.level = MineKartLevel() # Reiniciar
                    else:
                        self.level.kart.jump()
                elif event.key == pygame.K_ESCAPE:
                    from .level import SCREEN_WIDTH # just for ref
                    # Voltar para o seletor de jogos
                    from scenes.game_selector import GameSelector
                    self.switch_to_scene(GameSelector(), use_transition=True)
            
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE:
                    self.level.kart.cancel_jump()

    def update(self):
        self.level.update()
        
        if self.level.game_over and not self.score_recorded:
            # Atualiza High Score apenas uma vez
            self.score_recorded = True
            final_points = self.level.score + int(self.level.distance // 100)
            if final_points > self.high_score:
                self.high_score = final_points
                from core.save_manager import SaveManager
                scores = SaveManager.get("high_scores", {})
                scores["mine_kart"] = self.high_score
                SaveManager.set("high_scores", scores)
                SaveManager.save()

    def draw(self, screen):
        self.level.draw(screen)
        
        if self.level.game_over:
            from core.asset_manager import AssetManager
            sub_font = AssetManager.get_font(None, 24)
            hs_surf = sub_font.render(f"BEST: {self.high_score}", True, (255, 200, 0))
            from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT
            hs_rect = hs_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
            screen.blit(hs_surf, hs_rect)
