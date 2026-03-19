import pytest
import pygame
from core.scene_manager import Scene, SceneManager

class MockScene(Scene):
    def __init__(self, name="Mock"):
        super().__init__()
        self.name = name
        self.terminated = False

    def terminate(self):
        self.terminated = True
    
    def draw(self, screen):
        pass
    
    def update(self):
        pass

def test_fade_transition_logic():
    # Inicializa pygame sem display para testes
    pygame.init()
    pygame.display.set_mode((1, 1), pygame.HIDDEN)
    
    scene1 = MockScene("Scene 1")
    scene2 = MockScene("Scene 2")
    manager = SceneManager(scene1)
    
    # Inicia transição com fade
    scene1.switch_to_scene(scene2, use_transition=True)
    
    # No primeiro update, is_fading deve ser True
    manager.update()
    assert manager.is_fading is True
    assert manager.alpha > 0
    assert manager.current_scene == scene1 # Ainda na cena 1
    
    # Simula frames até atingir alpha 255
    frames_needed = (255 // manager.fade_speed) + 1
    for _ in range(frames_needed):
        manager.update()
    
    # Agora deve ter trocado de cena
    assert manager.current_scene == scene2
    assert scene1.terminated is True
    assert manager.is_fading is False
    # Alpha chega em 255 e imediatamente começa a descer no mesmo update
    assert manager.alpha < 255 
    
    # Simula frames até alpha voltar a 0
    for _ in range(frames_needed + 1):
        manager.update()
        
    assert manager.alpha == 0
    pygame.quit()

def test_immediate_transition_logic():
    pygame.init()
    pygame.display.set_mode((1, 1), pygame.HIDDEN)
    
    scene1 = MockScene("Scene 1")
    scene2 = MockScene("Scene 2")
    manager = SceneManager(scene1)
    
    # Inicia transição Imediata
    scene1.switch_to_scene(scene2, use_transition=False)
    
    manager.update()
    assert manager.current_scene == scene2
    assert scene1.terminated is True
    assert manager.is_fading is False
    assert manager.alpha == 0
    
    pygame.quit()
