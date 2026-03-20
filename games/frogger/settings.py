# games/frogger/settings.py

# Configurações de Grade
GRID_SIZE = 40
COLS = 16
ROWS = 9

# Cores de Placeholder
COLOR_FROG = (0, 255, 0)
COLOR_CAR = (255, 0, 0)
COLOR_LOG = (139, 69, 19)
COLOR_TURTLE = (50, 150, 50)
COLOR_WATER = (0, 0, 255)
COLOR_GRASS = (34, 139, 34)
COLOR_ROAD = (50, 50, 50)
COLOR_GOAL = (255, 215, 0)

# Velocidades (pixels por frame)
LANE_SPEEDS = [
    0,      # Row 0: Goal (Safe)
    -1.5,   # Row 1: River
    2.2,    # Row 2: River
    -1.8,   # Row 3: River
    0,      # Row 4: Median (Safe)
    -2.5,   # Row 5: Road
    3.0,    # Row 6: Road
    -2.0,   # Row 7: Road
    0       # Row 8: Start (Safe)
]

# Configurações de Gameplay
INITIAL_LIVES = 3
STEP_TIME = 0.15  # Segundos para a animação do pulo
LEVEL_TIMER = 30  # Segundos por tentativa
