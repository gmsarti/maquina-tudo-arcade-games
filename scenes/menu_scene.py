import pygame
from core.scene_manager import Scene
from core.settings import COLOR_TEXT, COLOR_ACCENT, SCREEN_WIDTH, SCREEN_HEIGHT
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from .game_selector import GameSelector
from .global_options import GlobalOptions

class MenuScene(Scene):
    """Cena de menu principal finalizada."""
    def __init__(self):
        super().__init__()
        self.options = ["Jogar", "Opções", "Sair"]
        self.selected_index = 0
        
        self.font_title = AssetManager.get_font("Arial", 64)
        self.font_menu = AssetManager.get_font("Arial", 32)
        
        skin = SaveManager.get("current_skin", "default")
        self.bg = AssetManager.get_image(f"skins/{skin}/ui/bg_main_menu.png")
        
        # Overlay pre-calculado para performance
        self.overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 100))

    def process_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_index = (self.selected_index - 1) % len(self.options)
                elif event.key == pygame.K_DOWN:
                    self.selected_index = (self.selected_index + 1) % len(self.options)
                elif event.key == pygame.K_RETURN:
                    self.execute_selection()

    def execute_selection(self):
        if self.selected_index == 0: # Jogar
            self.switch_to_scene(GameSelector(), use_transition=True)
        elif self.selected_index == 1: # Opções
            self.switch_to_scene(GlobalOptions(), use_transition=True)
        elif self.selected_index == 2: # Sair
            pygame.event.post(pygame.event.Event(pygame.QUIT))

    def update(self):
        pass

    def draw(self, screen):
        # Fundo
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill((15, 15, 20))
        
        # Overlay semi-transparente para legibilidade do texto
        screen.blit(self.overlay, (0, 0))
        
        # Título (Posicionado um pouco mais para cima)
        title_surface = self.font_title.render("MAQUINA TUDO", True, COLOR_ACCENT)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 100))
        screen.blit(title_surface, title_rect)
        
        # Menu
        for i, option in enumerate(self.options):
            color = COLOR_TEXT
            prefix = ""
            if i == self.selected_index:
                color = COLOR_ACCENT
                prefix = "> "
            
            surf = self.font_menu.render(f"{prefix}{option}", True, color)
            rect = surf.get_rect(center=(SCREEN_WIDTH // 2, 230 + i * 50))
            screen.blit(surf, rect)
