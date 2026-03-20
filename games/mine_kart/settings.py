import pygame

# Configurações de exibição herdadas do core
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT

# Velocidades e Física
SCROLL_SPEED = 5
GRAVITY = 0.8
JUMP_FORCE = -14
JUMP_HOLD_GRAVITY = 0.3
JUMP_HOLD_TIME = 15 # frames

# Cores
COLOR_TRACK = (100, 100, 100)
COLOR_KART = (200, 50, 50)
COLOR_OBSTACLE = (150, 75, 0)
COLOR_COIN = (255, 215, 0)

# Dimensões
KART_WIDTH = 48
KART_HEIGHT = 32
TRACK_HEIGHT = 40
CHUNK_WIDTH = SCREEN_WIDTH
