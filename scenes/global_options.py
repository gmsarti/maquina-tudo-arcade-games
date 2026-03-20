import pygame
from core.scene_manager import Scene
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_TEXT, COLOR_ACCENT

class GlobalOptions(Scene):
    """Cena de opções globais."""
    def __init__(self):
        super().__init__()
        self.volume = SaveManager.get("volume", 50)
        self.selected_index = 0
        self.options = ["Volume", "Skin (Em breve)", "Voltar"]
        
        self.font_title = AssetManager.get_font(None, 48)
        self.font_item = AssetManager.get_font(None, 32)
        self.font_hint = AssetManager.get_font(None, 20)
        
        skin = SaveManager.get("current_skin", "default")
        self.bg = AssetManager.get_image(f"skins/{skin}/ui/bg_options.png")
        
        # Overlay pre-calculado
        self.overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 130))

    def process_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_index = (self.selected_index - 1) % len(self.options)
                elif event.key == pygame.K_DOWN:
                    self.selected_index = (self.selected_index + 1) % len(self.options)
                
                # Controle de Volume
                if self.selected_index == 0:
                    if event.key == pygame.K_LEFT:
                        self.volume = max(0, self.volume - 5)
                        self.apply_volume()
                    elif event.key == pygame. K_RIGHT:
                        self.volume = min(100, self.volume + 5)
                        self.apply_volume()
                
                if event.key == pygame.K_RETURN:
                    if self.selected_index == 2: # Voltar
                        from .menu_scene import MenuScene
                        self.switch_to_scene(MenuScene(), use_transition=True)
                
                elif event.key == pygame.K_ESCAPE:
                    from .menu_scene import MenuScene
                    self.switch_to_scene(MenuScene(), use_transition=True)

    def apply_volume(self):
        """Aplica o volume globalmente."""
        pygame.mixer.music.set_volume(self.volume / 100.0)
        # Salva no SaveManager
        SaveManager.set("volume", self.volume)
        SaveManager.save()

    def update(self):
        pass

    def draw(self, screen):
        # Fundo
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill((15, 15, 20))
        
        # Overlay semi-transparente para legibilidade
        screen.blit(self.overlay, (0, 0))
        
        # Título
        title_surf = self.font_title.render("OPÇÕES", True, COLOR_ACCENT)
        title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title_surf, title_rect)

        # Itens
        for i, opt in enumerate(self.options):
            color = COLOR_TEXT
            if i == self.selected_index:
                color = COLOR_ACCENT
            
            text = opt
            if i == 0: # Volume slider visual
                bar_len = 10
                filled = int((self.volume / 100.0) * bar_len)
                bar = "[" + "=" * filled + "-" * (bar_len - filled) + "]"
                text = f"Volume: {bar} {self.volume}%"

            item_surf = self.font_item.render(text, True, color)
            item_rect = item_surf.get_rect(center=(SCREEN_WIDTH // 2, 180 + i * 60))
            screen.blit(item_surf, item_rect)

        # Dicas
        hint_surf = self.font_hint.render("Setas para Navegar | Esquerda/Direita para Volume | ESC para Voltar", True, (150, 150, 150))
        hint_rect = hint_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        screen.blit(hint_surf, hint_rect)
