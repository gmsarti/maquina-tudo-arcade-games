import os
import json
import pytest
from core.save_manager import SaveManager
from core.settings import SAVE_FILE

@pytest.fixture(autouse=True)
def cleanup_save_file():
    """Remove o arquivo de save temporário e reseta o estado do SaveManager."""
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)
    
    # Reseta o estado interno do SaveManager para os valores padrão
    SaveManager._data = {
        "volume": 0.5,
        "current_skin": "default",
        "high_scores": {}
    }
    
    yield
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)

def test_save_and_load():
    # Setup inicial
    SaveManager.set("volume", 0.7)
    SaveManager.set("current_skin", "neon")
    SaveManager.save()
    
    assert os.path.exists(SAVE_FILE)
    
    # Reinicia o cache e carrega do arquivo
    SaveManager._data = {}
    SaveManager.load()
    
    assert SaveManager.get("volume") == 0.7
    assert SaveManager.get("current_skin") == "neon"

def test_load_non_existent_file():
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)
    
    data = SaveManager.load()
    assert "volume" in data
    assert data["volume"] == 0.5 # Default
