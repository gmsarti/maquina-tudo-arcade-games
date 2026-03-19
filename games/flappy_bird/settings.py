# games/flappy_bird/settings.py

# Física do Pássaro
GRAVITY = 0.5
FLAP_POWER = -7
MAX_FALL_SPEED = 10
BIRD_X_POS = 100

# Spawn de Canos
PIPE_SPEED = 3
PIPE_FREQUENCY = 1500  # milissegundos
PIPE_GAP = 120        # espaço entre o cano de cima e o de baixo
PIPE_MIN_HEIGHT = 50   # altura mínima do cano
PIPE_MAX_HEIGHT = 200  # altura máxima do cano (baseado na resolução 360px)

# Cores auxiliares (se não houver assets)
COLOR_BIRD = (255, 200, 0)
COLOR_PIPE = (50, 200, 50)
