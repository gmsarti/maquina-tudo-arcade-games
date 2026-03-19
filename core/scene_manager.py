import pygame
from .asset_manager import AssetManager
from .settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Scene:
    """Classe base para todas as cenas do jogo."""
    def __init__(self):
        self.next_scene = self
        self.use_transition = False

    def process_input(self, events):
        """Processa eventos do Pygame."""
        pass

    def update(self):
        """Atualiza a lógica da cena."""
        pass

    def draw(self, screen):
        """Renderiza a cena na tela."""
        pass

    def switch_to_scene(self, next_scene, use_transition=False):
        """Define a próxima cena a ser carregada."""
        self.next_scene = next_scene
        self.use_transition = use_transition

    def terminate(self):
        """Limpeza de recursos ao sair da cena."""
        pass

class SceneManager:
    """Gerenciador de transição entre cenas com suporte a Fade."""
    def __init__(self, initial_scene):
        self.current_scene = initial_scene
        self.next_scene = None
        self.alpha = 0
        self.fade_speed = 10
        self.is_fading = False
        self.fade_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.fade_surface.fill((0, 0, 0))

    def transition_to(self, next_scene):
        """Inicia uma transição suave para a próxima cena."""
        if not self.is_fading:
            self.next_scene = next_scene
            self.is_fading = True
            self.alpha = 0

    def update(self):
        """Atualiza a cena atual e gerencia a lógica de fade."""
        # Se houve pedido de troca de cena
        if self.current_scene != self.current_scene.next_scene:
            if self.current_scene.use_transition:
                self.transition_to(self.current_scene.next_scene)
                # Reset next_scene para não disparar novamente o pedido, 
                # o transition_to cuidará da troca real.
                self.current_scene.next_scene = self.current_scene
            else:
                # Troca imediata (Sem Fade)
                AssetManager.clear_cache()
                self.current_scene.terminate()
                self.current_scene = self.current_scene.next_scene

        if self.is_fading:
            self.alpha += self.fade_speed
            if self.alpha >= 255:
                self.alpha = 255
                # Ponto de troca: limpa cache e alterna cena
                AssetManager.clear_cache()
                self.current_scene.terminate()
                self.current_scene = self.next_scene
                self.next_scene = None
                self.is_fading = False # Começa fade-in (implícito na UI)
        
        # Se alpha > 0 e não estamos em fade-out (is_fading=True), estamos em fade-in
        if not self.is_fading and self.alpha > 0:
            self.alpha -= self.fade_speed
            if self.alpha < 0:
                self.alpha = 0

        self.current_scene.update()

    def process_input(self, events):
        """Bloqueia input durante o auge do fade se necessário, ou apenas repassa."""
        if self.alpha < 200: # Evita inputs acidentais durante o fade profundo
            self.current_scene.process_input(events)

    def draw(self, screen):
        """Renderiza a cena e aplica o overlay de fade."""
        self.current_scene.draw(screen)
        
        if self.alpha > 0:
            self.fade_surface.set_alpha(self.alpha)
            screen.blit(self.fade_surface, (0, 0))
