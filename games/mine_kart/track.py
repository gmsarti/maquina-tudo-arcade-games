import pygame
import random
from core.asset_manager import AssetManager
from core.save_manager import SaveManager
from .settings import *

class TrackSegment(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        skin = SaveManager.get("current_skin", "default")
        self.image = AssetManager.get_image(f"skins/{skin}/mine_kart/sprites/track.png")
        if self.image:
            # Redimensionar ou criar uma superfície repetida para cobrir a largura
            self.image = pygame.transform.scale(self.image, (width, height))
        else:
            self.image = pygame.Surface((width, height))
            self.image.fill(COLOR_TRACK)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect.x -= SCROLL_SPEED
        if self.rect.right < 0:
            self.kill()

class ChunkManager:
    """Gera blocos de pista dinamicamente."""
    def __init__(self, track_group, obstacle_group, collectible_group):
        self.track_group = track_group
        self.obstacle_group = obstacle_group
        self.collectible_group = collectible_group
        self.next_chunk_x = 0
        self.chunk_width = CHUNK_WIDTH
        
        # Gerar o primeiro chunk (plano)
        self.spawn_chunk(is_start=True)

    def spawn_chunk(self, is_start=False):
        # Chunks são compostos por uma série de plataformas
        # Para simplificar, cada chunk tem SCREEN_WIDTH de largura
        if is_start:
            # Chunk inicial seguro (chão inteiro)
            segment = TrackSegment(self.next_chunk_x, SCREEN_HEIGHT - 60, self.chunk_width, 60)
            self.track_group.add(segment)
        else:
            # Chunk aleatório (com buracos e plataformas)
            choice = random.randint(0, 2)
            if choice == 0:
                # Três plataformas com buracos
                w = self.chunk_width // 4
                for i in range(3):
                    segment = TrackSegment(self.next_chunk_x + i * (w + 50), SCREEN_HEIGHT - 60, w, 60)
                    self.track_group.add(segment)
            elif choice == 1:
                # Plataformas em escada
                w = self.chunk_width // 3
                for i in range(2):
                    seg_x = self.next_chunk_x + i * (w + 100)
                    seg_y = SCREEN_HEIGHT - 60 - i * 40
                    segment = TrackSegment(seg_x, seg_y, w, 40)
                    self.track_group.add(segment)
                    
                    # Adicionar gema na plataforma mais alta
                    if i == 1:
                        from .collectibles import Gem
                        self.collectible_group.add(Gem(seg_x + w // 2, seg_y - 20))
                        
                        # Adicionar Boost raramente
                        if random.random() < 0.3:
                            from .collectibles import Boost
                            self.collectible_group.add(Boost(seg_x + w // 4, seg_y - 20))
            else:
                # Plataforma única centralizada com barricada
                w = self.chunk_width // 2
                seg_x = self.next_chunk_x + 100
                seg_y = SCREEN_HEIGHT - 80
                segment = TrackSegment(seg_x, seg_y, w, 60)
                self.track_group.add(segment)
                
                from .obstacles import Barricade
                self.obstacle_group.add(Barricade(seg_x + w // 2, seg_y))
                
                from .collectibles import Coin
                self.collectible_group.add(Coin(seg_x + w // 4, seg_y - 40))
                self.collectible_group.add(Coin(seg_x + 3 * w // 4, seg_y - 40))

        self.next_chunk_x += self.chunk_width

    def update(self):
        # Se o final do último chunk estiver chegando na tela, gera o próximo
        # Como o eixo X do mundo é relativo à tela, precisamos rastrear a posição do "cursor de spawn"
        # que diminui a cada frame.
        self.next_chunk_x -= SCROLL_SPEED
        
        if self.next_chunk_x < SCREEN_WIDTH:
            self.spawn_chunk()
