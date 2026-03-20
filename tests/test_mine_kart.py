import pytest
import pygame
from games.mine_kart.kart import Kart
from games.mine_kart.settings import *
from games.mine_kart.track import TrackSegment, ChunkManager
from games.mine_kart.obstacles import Barricade
from games.mine_kart.collectibles import Coin, Gem
from games.mine_kart.level import MineKartLevel
from games.mine_kart.scene import MineKartScene

@pytest.fixture(autouse=True)
def setup_pygame():
    pygame.init()
    # Abrir uma janela invisível para permitir operações de Surface e Font
    pygame.display.set_mode((1, 1), pygame.HIDDEN)
    yield
    pygame.quit()

def test_kart_gravity_and_float_pos():
    kart = Kart(100, 100)
    initial_y = kart.y
    initial_rect_y = kart.rect.y
    
    # Aplicar gravidade (0.8)
    kart.apply_gravity()
    assert kart.y == initial_y + GRAVITY
    assert kart.rect.y == int(kart.y)
    
    # Aplicar mais uma vez para mudar o rect.y
    kart.apply_gravity()
    assert kart.y == initial_y + GRAVITY * 2 + GRAVITY # velocity_y acumula
    # velocity_y foi 0.8 no frame 1, agora é 1.6 no frame 2. Total y = 100 + 0.8 + 1.6 = 102.4
    assert kart.rect.y == 102

def test_kart_jump_mechanics():
    kart = Kart(100, 100)
    kart.is_grounded = True
    kart.jump()
    assert kart.velocity_y == JUMP_FORCE
    assert kart.is_jumping == True
    assert kart.is_grounded == False
    assert kart.jump_hold_timer == JUMP_HOLD_TIME

    # Testar cancelamento do pulo
    kart.cancel_jump()
    assert kart.is_jumping == False
    assert kart.jump_hold_timer == 0

def test_entities_scrolling():
    # Testar se todos os tipos de entidades rolam corretamente
    segment = TrackSegment(100, 100, 50, 50)
    obstacle = Barricade(100, 100)
    collectible = Coin(100, 100)
    
    entities = [segment, obstacle, collectible]
    for e in entities:
        initial_x = e.rect.x
        e.update()
        assert e.rect.x == initial_x - SCROLL_SPEED

def test_chunk_manager_integration():
    tracks = pygame.sprite.Group()
    obstacles = pygame.sprite.Group()
    collectibles = pygame.sprite.Group()
    manager = ChunkManager(tracks, obstacles, collectibles)
    
    # Verificar se as listas de dependências estão corretas
    assert manager.track_group == tracks
    assert manager.obstacle_group == obstacles
    assert manager.collectible_group == collectibles
    
    # Forçar spawn
    old_count = len(tracks)
    manager.next_chunk_x = 0
    manager.spawn_chunk()
    assert len(tracks) > old_count

def test_level_progression_and_collisions():
    level = MineKartLevel()
    initial_score = level.score
    initial_lives = level.lives
    
    # 1. Testar coleta
    coin = Coin(level.kart.rect.centerx, level.kart.rect.centery)
    level.collectibles.add(coin)
    level.check_collisions()
    assert level.score > initial_score
    assert len(level.collectibles) == 0
    
    # 2. Testar dano por obstáculo
    obstacle = Barricade(level.kart.rect.centerx, level.kart.rect.centery)
    level.obstacles.add(obstacle)
    level.check_collisions()
    assert level.lives < initial_lives
    
    # 3. Testar Game Over
    level.lives = 1
    level.take_damage()
    assert level.game_over == True

def test_tunneling_prevention():
    level = MineKartLevel()
    track = TrackSegment(100, 200, 200, 50)
    level.tracks.add(track)
    
    # Posicionar kart logo acima do trilho com alta velocidade vertical
    level.kart.rect.bottom = track.rect.top - 5
    level.kart.y = float(level.kart.rect.y)
    level.kart.velocity_y = 20 
    
    # Atualizar para mover o kart para dentro do trilho
    level.kart.update() 
    assert level.kart.rect.bottom > track.rect.top # Confirmar que "passou" do topo
    
    level.check_collisions()
    # Deve detectar a colisão e travar no topo
    assert level.kart.rect.bottom == track.rect.top
    assert level.kart.is_grounded == True
    assert level.kart.velocity_y == 0

def test_scene_input_handling():
    scene = MineKartScene()
    scene.level.kart.is_grounded = True # Forçar estado para permitir pulo
    
    # Simular evento de pressionar espaço
    event_down = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
    scene.process_input([event_down])
    assert scene.level.kart.is_jumping == True
    
    # Simular evento de soltar espaço
    event_up = pygame.event.Event(pygame.KEYUP, key=pygame.K_SPACE)
    scene.process_input([event_up])
    assert scene.level.kart.is_jumping == False
