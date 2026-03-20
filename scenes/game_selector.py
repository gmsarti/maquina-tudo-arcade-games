import pygame
from core.scene_manager import Scene
from core.asset_manager import AssetManager
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_TEXT, COLOR_ACCENT
from games.flappy_bird.scene import FlappyScene
from games.geraldos_quest.scene import GeraldoScene

from games.frogger.scene import FroggerScene
from games.mine_kart.scene import MineKartScene

class GameSelector(Scene):
    """Cena de seleção de jogos."""
    def __init__(self):
        super().__init__()
        self.games = [
            {"name": "Flappy Bird", "scene": FlappyScene, "available": True},
            {"name": "Geraldo's Quest", "scene": GeraldoScene, "available": True},
            {"name": "Frogger", "scene": FroggerScene, "available": True},
            {"name": "Mine Kart", "scene": MineKartScene, "available": True},
        ]
        self.selected_index = 0
        self.font_title = AssetManager.get_font(None, 48)
        self.font_item = AssetManager.get_font(None, 32)
        self.font_hint = AssetManager.get_font(None, 20)
        
        from core.save_manager import SaveManager
        skin = SaveManager.get("current_skin", "default")
        self.bg = AssetManager.get_image(f"skins/{skin}/ui/bg_game_selector.png")
        
        # Overlay pre-calculado
        self.overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 130))

    def process_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_index = (self.selected_index - 1) % len(self.games)
                elif event.key == pygame.K_DOWN:
                    self.selected_index = (self.selected_index + 1) % len(self.games)
                elif event.key == pygame.K_RETURN:
                    game = self.games[self.selected_index]
                    if game["available"] and game["scene"]:
                        self.switch_to_scene(game["scene"](), use_transition=True)
                elif event.key == pygame.K_ESCAPE:
                    from .menu_scene import MenuScene
                    self.switch_to_scene(MenuScene(), use_transition=True)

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
        title_surf = self.font_title.render("SELECIONE O JOGO", True, COLOR_ACCENT)
        title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title_surf, title_rect)

        # Lista de jogos (Começando um pouco mais para cima)
        start_y = 160
        for i, game in enumerate(self.games):
            color = COLOR_TEXT
            prefix = "  "
            if i == self.selected_index:
                color = COLOR_ACCENT
                prefix = "> "
            
            text = f"{prefix}{game['name']}"
            if not game["available"]:
                text += " (Em breve)"
                if i != self.selected_index:
                    color = (100, 100, 100) # Cinza para não disponível

            item_surf = self.font_item.render(text, True, color)
            item_rect = item_surf.get_rect(center=(SCREEN_WIDTH // 2, start_y + i * 50))
            screen.blit(item_surf, item_rect)

        # Dicas
        hint_surf = self.font_hint.render("Setas para Navegar | ENTER para Jogar | ESC para Voltar", True, (150, 150, 150))
        hint_rect = hint_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        screen.blit(hint_surf, hint_rect)
