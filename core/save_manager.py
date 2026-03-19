import json
import os
from .settings import SAVE_FILE, DEFAULT_VOLUME

class SaveManager:
    """Gerenciador de leitura/escrita de dados persistentes (JSON)."""
    
    _data = {
        "volume": DEFAULT_VOLUME,
        "current_skin": "default",
        "high_scores": {}
    }

    @classmethod
    def load(cls):
        """Carrega dados do arquivo JSON se ele existir."""
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, 'r') as f:
                    cls._data.update(json.load(f))
            except (json.JSONDecodeError, IOError) as e:
                print(f"Erro ao carregar dados de salvamento: {e}")
        return cls._data

    @classmethod
    def save(cls):
        """Escreve os dados atuais no arquivo JSON."""
        try:
            with open(SAVE_FILE, 'w') as f:
                json.dump(cls._data, f, indent=4)
        except IOError as e:
            print(f"Erro ao salvar dados: {e}")

    @classmethod
    def get(cls, key, default=None):
        """Obtém um valor do cache de dados."""
        return cls._data.get(key, default)

    @classmethod
    def set(cls, key, value):
        """Define um valor no cache de dados (requer save() para persistir)."""
        cls._data[key] = value
