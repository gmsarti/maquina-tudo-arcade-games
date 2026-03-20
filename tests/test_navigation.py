import pytest
import pygame
from unittest.mock import MagicMock, patch
from core.scene_manager import SceneManager
from scenes.menu_scene import MenuScene
from scenes.game_selector import GameSelector
from scenes.global_options import GlobalOptions
from games.flappy_bird.scene import FlappyScene
from games.frogger.scene import FroggerScene
from games.geraldos_quest.scene import GeraldoScene
from games.mine_kart.scene import MineKartScene
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT

@pytest.fixture(autouse=True)
def mock_pygame_init():
    import os
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    yield
    pygame.quit()

@pytest.fixture
def mock_assets():
    with patch('core.asset_manager.AssetManager.get_image', return_value=pygame.Surface((32, 32))), \
         patch('core.asset_manager.AssetManager.get_font', return_value=pygame.font.SysFont(None, 24)), \
         patch('core.asset_manager.AssetManager.get_sound', return_value=MagicMock()):
        yield

def test_menu_scene_no_esc_quit(mock_assets):
    scene = MenuScene()
    manager = SceneManager(scene)
    
    # Simulate ESC key
    esc_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    scene.process_input([esc_event])
    
    # Check if a QUIT event was posted (it shouldn't be)
    assert pygame.QUIT not in [e.type for e in pygame.event.get()]
    # Ensure no scene change requested
    assert scene.next_scene == scene

def test_game_selector_esc_returns_to_menu(mock_assets):
    scene = GameSelector()
    manager = SceneManager(scene)
    
    esc_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    scene.process_input([esc_event])
    
    # Should have requested a transition
    assert isinstance(scene.next_scene, MenuScene)
    
    # Pump updates until transition completes
    for _ in range(50):
        manager.update()
    
    assert isinstance(manager.current_scene, MenuScene)

def test_flappy_bird_esc_returns_to_selector(mock_assets):
    scene = FlappyScene()
    manager = SceneManager(scene)
    
    esc_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    scene.process_input([esc_event])
    
    assert isinstance(scene.next_scene, GameSelector)
    
    for _ in range(50):
        manager.update()
    
    assert isinstance(manager.current_scene, GameSelector)

def test_frogger_esc_returns_to_selector(mock_assets):
    scene = FroggerScene()
    manager = SceneManager(scene)
    
    esc_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    scene.process_input([esc_event])
    
    assert isinstance(scene.next_scene, GameSelector)
    
    for _ in range(50):
        manager.update()
    
    assert isinstance(manager.current_scene, GameSelector)

def test_geraldos_quest_esc_returns_to_selector(mock_assets):
    scene = GeraldoScene()
    manager = SceneManager(scene)
    
    esc_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    scene.process_input([esc_event])
    
    assert isinstance(scene.next_scene, GameSelector)
    
    for _ in range(50):
        manager.update()
    
    assert isinstance(manager.current_scene, GameSelector)

def test_mine_kart_esc_returns_to_selector(mock_assets):
    scene = MineKartScene()
    manager = SceneManager(scene)
    
    esc_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    scene.process_input([esc_event])
    
    assert isinstance(scene.next_scene, GameSelector)
    
    for _ in range(50):
        manager.update()
    
    assert isinstance(manager.current_scene, GameSelector)

def test_options_esc_returns_to_menu(mock_assets):
    scene = GlobalOptions()
    manager = SceneManager(scene)
    
    esc_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    scene.process_input([esc_event])
    
    assert isinstance(scene.next_scene, MenuScene)
    
    for _ in range(50):
        manager.update()
    
    assert isinstance(manager.current_scene, MenuScene)
