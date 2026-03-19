import pygame

# Player settings
PLAYER_SPEED = 5
PLAYER_SIZE = 32
PLAYER_COLOR = (100, 200, 100)

# Bullet settings
BULLET_SPEED = 8
BULLET_SIZE = 8
BULLET_COLOR = (255, 255, 0)
BULLET_COOLDOWN = 200 # milliseconds

# Enemy settings
ENEMY_SPEED_MIN = 1.5
ENEMY_SPEED_MAX = 3.0
ENEMY_SIZE = 32
ENEMY_COLOR = (255, 100, 100)
SPAWN_RATE_START = 2000 # milliseconds
SPAWN_RATE_MIN = 500
SPAWN_DECREMENT = 50

# Power-up settings
POWERUP_SIZE = 20
POWERUP_DURATION = 5000 # 5 seconds
POWERUP_COLORS = {
    "rapid_fire": (255, 150, 0),
    "speed": (0, 255, 255),
    "shield": (200, 200, 255)
}

# Wave settings
INITIAL_ENEMIES = 5
WAVE_ENEMIES_INCREMENT = 3
