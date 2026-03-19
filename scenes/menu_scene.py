import pygame
from core.scene_manager import Scene
from core.settings import COLOR_TEXT, COLOR_ACCENT, SCREEN_WIDTH, SCREEN_HEIGHT

class MenuScene(Scene):
    """Cena de menu principal (POC)."""
    def __init__(self):
        super().__init__()
        self.font_title = pygame.font.SysFont("Arial", 48)
        self.font_sub = pygame.font.SysFont("Arial", 24)

    def draw(self, screen):
        title_surface = self.font_title.render("MENU PRINCIPAL", True, COLOR_ACCENT)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        screen.blit(title_surface, title_rect)
        
        sub_surface = self.font_sub.render("Pressione ESC para Sair", True, COLOR_TEXT)
        sub_rect = sub_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
        screen.blit(sub_surface, sub_rect)
