"""
Pytest configuration and fixtures for testing.
"""
import sys
import os
import pytest
from unittest.mock import MagicMock, patch

# Add source directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))


@pytest.fixture(scope='session', autouse=True)
def mock_pygame():
    """Mock pygame modules to avoid display initialization during tests."""
    # Mock pygame modules before any imports
    pygame_mock = MagicMock()
    pygame_mock.init.return_value = None
    pygame_mock.display.set_mode.return_value = MagicMock()
    pygame_mock.time.get_ticks.return_value = 0
    pygame_mock.time.Clock.return_value = MagicMock()
    pygame_mock.event.get.return_value = []
    pygame_mock.key.get_pressed.return_value = {}
    pygame_mock.mouse.get_pos.return_value = (0, 0)
    pygame_mock.mouse.get_pressed.return_value = (False, False, False)
    pygame_mock.QUIT = 12
    pygame_mock.KEYDOWN = 2
    pygame_mock.KEYUP = 3
    pygame_mock.MOUSEBUTTONDOWN = 5
    pygame_mock.K_F5 = 286
    
    # Mock sprite module
    sprite_mock = MagicMock()
    sprite_mock.Sprite = MagicMock()
    sprite_mock.Group = MagicMock()
    sprite_mock.GroupSingle = MagicMock()
    sprite_mock.collide_circle_ratio.return_value = MagicMock()
    sprite_mock.spritecollideany.return_value = None
    sprite_mock.spritecollide.return_value = []
    
    # Mock Surface
    surface_mock = MagicMock()
    surface_mock.get_rect.return_value = MagicMock(x=0, y=0, width=100, height=100, centerx=50, bottom=100, right=100)
    surface_mock.get_alpha.return_value = 255
    surface_mock.set_alpha = MagicMock()
    surface_mock.blit = MagicMock()
    surface_mock.fill = MagicMock()
    
    # Apply mocks
    modules_to_mock = {
        'pygame': pygame_mock,
        'pygame.display': pygame_mock.display,
        'pygame.time': pygame_mock.time,
        'pygame.event': pygame_mock.event,
        'pygame.key': pygame_mock.key,
        'pygame.mouse': pygame_mock.mouse,
        'pygame.sprite': sprite_mock,
        'pygame.Surface': lambda: surface_mock,
    }
    
    with patch.dict('sys.modules', modules_to_mock):
        yield pygame_mock


@pytest.fixture
def mock_game_info():
    """Provide a mock game info dictionary."""
    return {
        'current time': 0.0,
        'level num': 1
    }


@pytest.fixture
def mock_constants():
    """Provide mock constants for testing."""
    return {
        'WALK': 'walk',
        'ATTACK': 'attack',
        'DIE': 'die',
        'FREEZE': 'freeze',
        'IDLE': 'idle',
        'FLY': 'fly',
        'EXPLODE': 'explode',
        'PLANT_HEALTH': 5,
        'NORMAL_HEALTH': 10,
        'LOSTHEAD_HEALTH': 5,
        'ZOMBIE_WALK_INTERVAL': 70,
        'ATTACK_INTERVAL': 1000,
        'ICE_SLOW_TIME': 2000,
        'FREEZE_TIME': 7500,
        'SCREEN_WIDTH': 800,
        'SCREEN_HEIGHT': 600,
    }
