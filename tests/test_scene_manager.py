import pytest
from core.scene_manager import Scene, SceneManager

class MockScene(Scene):
    def __init__(self, name="Mock"):
        super().__init__()
        self.name = name
        self.terminated = False

    def terminate(self):
        self.terminated = True

def test_scene_initialization():
    scene = MockScene()
    assert scene.next_scene == scene

def test_scene_manager_transition():
    scene1 = MockScene("Scene 1")
    scene2 = MockScene("Scene 2")
    manager = SceneManager(scene1)
    
    assert manager.current_scene == scene1
    
    # Trigger transition
    scene1.switch_to_scene(scene2)
    manager.update()
    
    assert manager.current_scene == scene2
    assert scene1.terminated is True
