# tests/test_frogger.py
import pytest
import pygame
from games.frogger.frog import Frog
from games.frogger.level import Level
from games.frogger.obstacle import Vehicle, Log
from games.frogger.settings import GRID_SIZE, COLS, ROWS, INITIAL_LIVES, LEVEL_TIMER

@pytest.fixture(autouse=True)
def setup_pygame():
    pygame.init()
    pygame.mixer.init()
    # Need a display to use .convert() and .convert_alpha()
    pygame.display.set_mode((640, 360), pygame.HIDDEN)
    yield
    pygame.quit()

# --- Frog Tests ---

def test_frog_initial_state():
    frog = Frog(5, 8)
    assert frog.grid_x == 5
    assert frog.grid_y == 8
    assert not frog.is_jumping
    assert not frog.on_log

def test_frog_movement_jump():
    frog = Frog(5, 8)
    frog.move(0, -1)
    assert frog.is_jumping
    assert frog.grid_y == 7
    # Before update, pos should still be at start
    assert frog.pos.y == 8 * GRID_SIZE + 2

def test_frog_animation_completion():
    frog = Frog(5, 8)
    frog.move(0, -1)
    frog.update(0.1) # STEP_TIME is 0.15
    assert frog.is_jumping
    frog.update(0.1) # Total 0.2
    assert not frog.is_jumping
    assert frog.pos.y == 7 * GRID_SIZE + 2

def test_frog_reset():
    frog = Frog(5, 8)
    frog.move(1, 0)
    frog.on_log = True
    frog.reset_position(2, 2)
    assert frog.grid_x == 2
    assert frog.grid_y == 2
    assert not frog.on_log
    assert not frog.is_jumping

# --- Obstacle Tests ---

def test_obstacle_wrap_around():
    # Width is GRID_SIZE, speed is positive
    obs = Vehicle(COLS - 1, 5, 10)
    # Move it past the right edge
    # COLS * GRID_SIZE is the window width
    obs.pos_x = (COLS * GRID_SIZE) + (GRID_SIZE * 4) 
    obs.update(1)
    # Should wrap to negative left
    assert obs.pos_x < 0

def test_obstacle_log_width():
    log = Log(0, 2, 2, width=GRID_SIZE * 3)
    # Com sprites, a largura é EXATA (sem o -4 do placeholder)
    assert log.rect.width == GRID_SIZE * 3

# --- Level Tests ---

def test_level_initialization():
    level = Level()
    assert level.lives == INITIAL_LIVES
    assert level.timer == LEVEL_TIMER
    assert len(level.vehicles) > 0
    assert len(level.logs) > 0

def test_level_death_by_water():
    level = Level()
    # Row 1 is River
    level.frog.grid_y = 1
    level.frog.is_jumping = False
    level.check_collisions()
    # No logs placed yet at this spot
    assert level.lives == INITIAL_LIVES - 1

def test_level_safe_on_log():
    level = Level()
    # Move frog to Row 1 (River)
    level.frog.grid_y = 1
    level.frog.pos = pygame.Vector2(0, 1 * GRID_SIZE + 2)
    level.frog.rect.topleft = level.frog.pos
    
    # Clear initial logs to avoid interference
    level.logs.empty()
    
    # Place a log at Row 1, Column 0
    log = Log(0, 1, 2)
    level.logs.add(log)
    
    level.check_collisions()
    assert level.lives == INITIAL_LIVES # Safe
    assert level.frog.on_log
    assert level.frog.log_speed == 2

def test_level_win_resets_frog():
    level = Level()
    level.frog.grid_y = 0 # Goal
    level.check_collisions()
    assert level.score >= 100
    # Frog should be back at start row
    assert level.frog.grid_y == ROWS - 1

def test_level_timer_death():
    level = Level()
    level.update(LEVEL_TIMER + 1) # Force timer out
    assert level.lives == INITIAL_LIVES - 1
    assert level.timer == LEVEL_TIMER # Reset timer

def test_level_game_over():
    level = Level()
    level.lives = 1
    level._handle_death()
    assert level.game_over
    assert level.lives == 0

def test_level_lateral_boundary_death():
    level = Level()
    # Frog at edge on a log
    level.frog.pos = pygame.Vector2(-10, 1 * GRID_SIZE)
    level.frog.rect.x = -10
    level.check_collisions()
    assert level.lives == INITIAL_LIVES - 1
