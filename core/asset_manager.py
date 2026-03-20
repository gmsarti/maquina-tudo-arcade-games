import pygame
import os
from .settings import ASSETS_DIR

class AssetManager:
    """Gerenciador central de assets com cache para otimização de memória."""
    _images = {}
    _fonts = {}
    _sounds = {}
    _music = {}

    @classmethod
    def get_image(cls, path, use_alpha=False):
        """Carrega e converte uma imagem se não estiver no cache."""
        if path not in cls._images:
            full_path = ASSETS_DIR / path
            if not full_path.exists():
                print(f"Erro: Asset não encontrado em {full_path}")
                return None
            
            image = pygame.image.load(str(full_path))
            # Otimização crítica para o RPi
            if use_alpha:
                cls._images[path] = image.convert_alpha()
            else:
                cls._images[path] = image.convert()
                
        return cls._images[path]

    @classmethod
    def get_font(cls, name, size):
        """Carrega uma fonte se não estiver no cache."""
        key = (name, size)
        if key not in cls._fonts:
            # Tenta carregar do sistema se não for um caminho
            if name and os.path.exists(name):
                cls._fonts[key] = pygame.font.Font(name, size)
            else:
                cls._fonts[key] = pygame.font.SysFont(name, size)
        return cls._fonts[key]

    @classmethod
    def get_sound(cls, path):
        """Carrega um efeito sonoro se não estiver no cache."""
        if path not in cls._sounds:
            full_path = ASSETS_DIR / path
            if not full_path.exists():
                print(f"Erro: Som não encontrado em {full_path}")
                return None
            cls._sounds[path] = pygame.mixer.Sound(str(full_path))
        return cls._sounds[path]

    @classmethod
    def clear_cache(cls):
        """Limpa o cache de assets para liberar memória."""
        cls._images.clear()
        cls._fonts.clear()
        cls._sounds.clear()
        cls._music.clear()
