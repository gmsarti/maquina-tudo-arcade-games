import pygame
from core.scene_manager import Scene
from core.settings import COLOR_TEXT, COLOR_ACCENT, SCREEN_WIDTH, SCREEN_HEIGHT
from scenes.menu_scene import MenuScene

class LoadingScene(Scene):
    """Cena de carregamento inicial (POC)."""
    def __init__(self):
        super().__init__()
        self.font = pygame.font.SysFont("Arial", 32)
        self.timer = 0
        self.loading_duration = 120 # 2 segundos a 60 FPS

    def update(self):
        self.timer += 1
        if self.timer >= self.loading_duration:
            # Simula transição automática para o Menu
            self.switch_to_scene(MenuScene(), use_transition=True)

    def draw(self, screen):
        text_surface = self.font.render("CARREGANDO...", True, COLOR_TEXT)
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(text_surface, text_rect)
        
        # Barra de progresso visual
        bar_width = 200
        progress = (self.timer / self.loading_duration) * bar_width
        pygame.draw.rect(screen, COLOR_ACCENT, (SCREEN_WIDTH // 2 - bar_width // 2, SCREEN_HEIGHT // 2 + 40, progress, 10))
