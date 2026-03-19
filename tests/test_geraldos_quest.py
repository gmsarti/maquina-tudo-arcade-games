import pytest
from unittest.mock import MagicMock, patch
import pygame
from games.geraldos_quest.player import Player
from games.geraldos_quest.enemy import Enemy
from games.geraldos_quest.bullet import Bullet
from games.geraldos_quest.powerup import PowerUp
from games.geraldos_quest.level import Level
from games.geraldos_quest.settings import PLAYER_SPEED, BULLET_SPEED, BULLET_COOLDOWN, POWERUP_DURATION
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT

@pytest.fixture(autouse=True)
def mock_pygame_display():
    # Use dummy video driver for headless testing
    import os
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    pygame.init()
    pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    yield
    pygame.quit()

@pytest.fixture
def mock_assets():
    with patch('core.asset_manager.AssetManager.get_image', return_value=pygame.Surface((32, 32))), \
         patch('core.asset_manager.AssetManager.get_font', return_value=pygame.font.SysFont(None, 24)):
        yield

def test_player_movement(mock_assets):
    player = Player()
    initial_pos = pygame.Vector2(player.pos)
    
    # Mock input to move right
    with patch('pygame.key.get_pressed') as mock_get_pressed:
        mock_keys = MagicMock()
        mock_keys.__getitem__.side_effect = lambda x: x == pygame.K_d
        mock_get_pressed.return_value = mock_keys
        
        player.update()
        assert player.pos.x > initial_pos.x
        assert player.pos.y == initial_pos.y

def test_player_boundary_check(mock_assets):
    player = Player()
    player.pos = pygame.Vector2(SCREEN_WIDTH - 15, SCREEN_HEIGHT // 2)
    
    with patch('pygame.key.get_pressed') as mock_get_pressed:
        mock_keys = MagicMock()
        mock_keys.__getitem__.side_effect = lambda x: x == pygame.K_d
        mock_get_pressed.return_value = mock_keys
        
        player.update()
        # Should be clamped at SCREEN_WIDTH - 16 (half PLAYER_SIZE)
        assert player.pos.x <= SCREEN_WIDTH - 16

def test_player_shooting_cooldown(mock_assets):
    player = Player()
    
    with patch('pygame.time.get_ticks', side_effect=[1000, 1005, 1201]):
        # First shot
        assert player.can_shoot() is True
        # Second shot too soon (cooldown is 200ms)
        assert player.can_shoot() is False
        # Third shot after cooldown
        assert player.can_shoot() is True

def test_bullet_movement_and_culling(mock_assets):
    bullet = Bullet((100, 100), pygame.Vector2(1, 0))
    initial_x = bullet.pos.x
    
    bullet.update()
    assert bullet.pos.x == initial_x + BULLET_SPEED
    
    # Test off-screen culling
    bullet.pos.x = SCREEN_WIDTH + 100
    group = pygame.sprite.Group(bullet)
    bullet.update()
    assert len(group) == 0

def test_enemy_stalking(mock_assets):
    player = Player()
    player.rect.center = (300, 300)
    enemy = Enemy(player)
    enemy.pos = pygame.Vector2(100, 100)
    enemy.rect.center = (100, 100)
    
    enemy.update()
    # Should move towards (300, 300)
    assert enemy.pos.x > 100
    assert enemy.pos.y > 100

def test_level_collisions_combat(mock_assets):
    level = Level()
    level.active = True
    player = level.player_group.sprite
    
    # Add enemy and bullet at same pos
    enemy = Enemy(player)
    enemy.rect.center = (200, 200)
    level.enemy_group.add(enemy)
    
    bullet = Bullet((200, 200), pygame.Vector2(1, 0))
    level.bullet_group.add(bullet)
    
    level.check_collisions()
    assert len(level.enemy_group) == 0
    assert len(level.bullet_group) == 0
    assert level.score == 10

def test_level_player_death(mock_assets):
    level = Level()
    level.active = True
    player = level.player_group.sprite
    
    # Enemy on top of player
    enemy = Enemy(player)
    enemy.rect.center = player.rect.center
    level.enemy_group.add(enemy)
    
    level.check_collisions()
    assert level.game_over is True

def test_powerup_rapid_fire(mock_assets):
    level = Level()
    player = level.player_group.sprite
    
    level.apply_powerup("rapid_fire")
    assert player.rapid_fire is True
    
    # Mock time to expire
    with patch('pygame.time.get_ticks', return_value=pygame.time.get_ticks() + POWERUP_DURATION + 1):
        level.update_powerups()
        assert player.rapid_fire is False

def test_level_save_score(mock_assets):
    level = Level()
    # Import GeraldoScene to test its update logic for saving
    from games.geraldos_quest.scene import GeraldoScene
    scene = GeraldoScene()
    scene.level.score = 100
    scene.level.game_over = True
    
    with patch('core.save_manager.SaveManager.set') as mock_set, \
         patch('core.save_manager.SaveManager.save') as mock_save:
        
        scene.update()
        assert mock_set.called
        assert mock_save.called
        # Check if "geraldos_quest" score was updated
        args, _ = mock_set.call_args
        assert args[0] == "high_scores"
        assert args[1]["geraldos_quest"] == 100
