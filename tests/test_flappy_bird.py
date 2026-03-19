import pytest
from unittest.mock import MagicMock, patch
import pygame
from games.flappy_bird.bird import Bird
from games.flappy_bird.pipe import Pipe
from games.flappy_bird.level import Level
from games.flappy_bird.settings import GRAVITY, FLAP_POWER, PIPE_SPEED, BIRD_X_POS, PIPE_FREQUENCY
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT

@pytest.fixture(autouse=True)
def mock_pygame_init():
    pygame.init()
    yield
    pygame.quit()

@pytest.fixture
def mock_assets():
    with patch('core.asset_manager.AssetManager.get_image', return_value=pygame.Surface((34, 24))), \
         patch('core.asset_manager.AssetManager.get_font', return_value=pygame.font.SysFont(None, 24)):
        yield

def test_bird_physics(mock_assets):
    bird = Bird()
    initial_y = bird.rect.y
    initial_velocity = bird.velocity
    
    # Test gravity
    bird.update()
    assert bird.velocity == initial_velocity + GRAVITY
    assert bird.rect.y == initial_y + int(bird.velocity)
    
    # Test flap
    bird.flap()
    assert bird.velocity == FLAP_POWER
    bird.update()
    assert bird.velocity == FLAP_POWER + GRAVITY

def test_pipe_movement_and_culling(mock_assets):
    # Mocking AssetManager to return a bigger surface for Pipe
    with patch('core.asset_manager.AssetManager.get_image', return_value=pygame.Surface((50, 400))):
        pipe = Pipe(SCREEN_WIDTH, 100)
    
    initial_x = pipe.rect.x
    
    # Test movement
    pipe.update()
    assert pipe.rect.x == initial_x - PIPE_SPEED
    
    # Test culling
    pipe.rect.right = -1
    group = pygame.sprite.Group(pipe)
    pipe.update()
    assert len(group) == 0

def test_level_scoring(mock_assets):
    level = Level()
    level.active = True
    
    # Add a pipe
    pipe = Pipe(BIRD_X_POS + 50, 100)
    level.pipe_group.add(pipe)
    
    # Bird hasn't passed yet
    level.update_score()
    assert level.score == 0
    
    # Bird passes pipe
    # Move pipe so its right edge is before bird's left edge
    bird = level.bird_group.sprite
    pipe.rect.right = bird.rect.left - 5
    level.update_score()
    assert level.score == 1
    assert pipe.passed is True
    
    # Score shouldn't increase twice for same pipe
    level.update_score()
    assert level.score == 1

def test_level_collision(mock_assets):
    level = Level()
    level.active = True
    bird = level.bird_group.sprite
    
    # Test collision with pipe
    # Place pipe exactly where bird is
    pipe = Pipe(bird.rect.x, bird.rect.y)
    level.pipe_group.add(pipe)
    level.check_collisions()
    assert level.game_over is True
    
    # Reset and test collision with floor
    level = Level()
    level.active = True
    bird = level.bird_group.sprite
    bird.rect.bottom = SCREEN_HEIGHT + 1
    level.check_collisions()
    assert level.game_over is True

def test_level_spawn_timing(mock_assets):
    # Mock return values for ALL potential calls to get_ticks
    # 1. Level() -> last_pipe_timer
    # 2. spawn_pipes() first call -> current_time
    # 3. spawn_pipes() second call -> current_time
    with patch('pygame.time.get_ticks', side_effect=[0, 100, 2000, 3000, 4000]):
        level = Level()
        level.last_pipe_timer = 0
        
        # At 100ms, should NOT spawn (100 - 0 <= 1500)
        level.spawn_pipes()
        assert len(level.pipe_group) == 0
        
        # At 2000ms, SHOULD spawn (2000 - 0 > 1500)
        level.spawn_pipes()
        assert len(level.pipe_group) == 2 # Top and Bottom pipe
