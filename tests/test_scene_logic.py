import pytest
import pygame
from scenes.game_selector import GameSelector
from scenes.global_options import GlobalOptions
from core.save_manager import SaveManager

@pytest.fixture(autouse=True)
def setup_pygame():
    pygame.init()
    pygame.display.set_mode((1, 1), pygame.HIDDEN)
    yield
    pygame.quit()

def test_game_selector_navigation():
    selector = GameSelector()
    initial_index = selector.selected_index
    
    # Simula seta para baixo
    event_down = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_DOWN)
    selector.process_input([event_down])
    assert selector.selected_index == (initial_index + 1) % len(selector.games)
    
    # Simula seta para cima
    event_up = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_UP)
    selector.process_input([event_up])
    assert selector.selected_index == initial_index

def test_global_options_volume_control():
    # Garante que temos um volume inicial conhecido
    SaveManager.set("volume", 50)
    options = GlobalOptions()
    
    # Seleciona volume (é o índice 0)
    options.selected_index = 0
    
    # Simula seta para direita (+5%)
    event_right = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT)
    options.process_input([event_right])
    assert options.volume == 55
    assert SaveManager.get("volume") == 55
    
    # Simula seta para esquerda (-5%)
    event_left = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT)
    options.process_input([event_left])
    assert options.volume == 50
    assert SaveManager.get("volume") == 50

def test_global_options_navigation():
    options = GlobalOptions()
    initial_index = options.selected_index
    
    # Seta para baixo
    event_down = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_DOWN)
    options.process_input([event_down])
    assert options.selected_index == 1
    
    # Seta para cima
    event_up = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_UP)
    options.process_input([event_up])
    assert options.selected_index == 0
