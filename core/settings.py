import pygame
from pathlib import Path

# Configurações de exibição
# Resolução interna base para o RPi 3 (640x360)
# Será escalonada se necessário pelo driver ou via código
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 360
FPS = 60

# Cores (Paleta moderna/Dark)
COLOR_BACKGROUND = (15, 15, 20)
COLOR_TEXT = (240, 240, 245)
COLOR_ACCENT = (100, 150, 255)
COLOR_LOADING_BAR = (50, 200, 100)

# Caminhos
BASE_DIR = Path(__file__).parent.parent
ASSETS_DIR = BASE_DIR / "assets"
SAVE_FILE = BASE_DIR / "save_data.json"

# Configurações de Áudio
DEFAULT_VOLUME = 0.5

# Nome da aplicação
APP_NAME = "Maquina Tudo Arcade"
