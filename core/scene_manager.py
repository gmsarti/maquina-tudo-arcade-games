import pygame

class Scene:
    """Classe base para todas as cenas do jogo."""
    def __init__(self):
        self.next_scene = self

    def process_input(self, events):
        """Processa eventos do Pygame."""
        pass

    def update(self):
        """Atualiza a lógica da cena."""
        pass

    def draw(self, screen):
        """Renderiza a cena na tela."""
        pass

    def switch_to_scene(self, next_scene):
        """Define a próxima cena a ser carregada."""
        self.next_scene = next_scene

    def terminate(self):
        """Limpeza de recursos ao sair da cena."""
        pass

class SceneManager:
    """Gerenciador de transição entre cenas."""
    def __init__(self, initial_scene):
        self.current_scene = initial_scene

    def update(self):
        """Atualiza a cena atual e verifica transições."""
        if self.current_scene != self.current_scene.next_scene:
            self.current_scene.terminate()
            self.current_scene = self.current_scene.next_scene
        self.current_scene.update()

    def process_input(self, events):
        """Repassa os eventos para a cena ativa."""
        self.current_scene.process_input(events)

    def draw(self, screen):
        """Repassa a renderização para a cena ativa."""
        self.current_scene.draw(screen)
