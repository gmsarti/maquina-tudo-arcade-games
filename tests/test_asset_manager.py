import pytest
from unittest.mock import MagicMock, patch
from core.asset_manager import AssetManager

@pytest.fixture(autouse=True)
def clear_asset_cache():
    AssetManager.clear_cache()
    yield
    AssetManager.clear_cache()

@patch("pathlib.Path.exists")
@patch("pygame.image.load")
def test_get_image_cache(mock_load, mock_exists):
    """Verifica se o cache do AssetManager funciona e evita múltiplos carregamentos de disco."""
    mock_exists.return_value = True
    # Configura o mock para retornar um objeto dummy (semelhante ao Surface do pygame)
    mock_surface = MagicMock()
    mock_load.return_value = mock_surface
    
    # Primeira chamada: deve carregar do "disco" (mock)
    img1 = AssetManager.get_image("test_icon.png")
    assert mock_load.call_count == 1
    
    # Segunda chamada: deve vir do cache
    img2 = AssetManager.get_image("test_icon.png")
    assert mock_load.call_count == 1
    assert img1 == img2

@patch("pygame.font.Font")
@patch("pygame.font.SysFont")
def test_get_font_cache(mock_sys_font, mock_font):
    """Verifica se o cache de fontes funciona."""
    mock_sys_font.return_value = MagicMock()
    
    f1 = AssetManager.get_font("Arial", 12)
    f2 = AssetManager.get_font("Arial", 12)
    
    assert mock_sys_font.call_count == 1
    assert f1 == f2
