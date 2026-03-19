from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS

def test_settings_values():
    """Valida se as configurações básicas estão corretas."""
    assert SCREEN_WIDTH == 640
    assert SCREEN_HEIGHT == 360
    assert FPS == 60
