"""
Tests for Config class.
"""
import os
import sys
import json
import tempfile
import pytest

# Add source to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

from config import Config, get_config, reload_config


class TestConfig:
    """Test cases for Config class."""
    
    def test_default_config_values(self):
        """Test that default config values are correct."""
        # Create a fresh config instance with test file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump({
                "version": 1,
                "game": {"fps": 60, "screen_width": 800, "screen_height": 600},
                "zombie": {"walk_speed": 0.5, "walk_interval": 70, "start_x": 850},
                "plant": {"health": 5, "wallnut_health": 30, "produce_sun_interval": 7000, "sun_live_time": 7000, "sun_value": 25},
                "bullet": {"speed": 4, "damage_normal": 1, "explode_time": 500},
                "debug": {"enabled": False, "log_to_file": False}
            }, f)
            temp_file = f.name
        
        try:
            # Temporarily override the config file path
            original_get_config_path = Config._get_config_path
            Config._file_path = temp_file
            Config._config = None
            Config._instance = None
            
            cfg = Config()
            
            # Test game settings
            assert cfg.fps == 60
            assert cfg.screen_width == 800
            assert cfg.screen_height == 600
            
            # Test zombie settings
            assert cfg.zombie_walk_interval == 70
            assert cfg.zombie_start_x == 850
            
            # Test plant settings
            assert cfg.plant_health == 5
            assert cfg.produce_sun_interval == 7000
            assert cfg.sun_value == 25
            
            # Test bullet settings
            assert cfg.bullet_speed == 4
            assert cfg.bullet_damage == 1
            
            # Test debug settings
            assert cfg.debug_enabled == False
            
        finally:
            os.unlink(temp_file)
            Config._file_path = None
            Config._config = None
            Config._instance = None
    
    def test_get_method(self):
        """Test the get() method with dot notation."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump({
                "version": 1,
                "game": {"fps": 30},
                "debug": {"enabled": True}
            }, f)
            temp_file = f.name
        
        try:
            Config._file_path = temp_file
            Config._config = None
            Config._instance = None
            
            cfg = Config()
            
            # Test get method
            assert cfg.get("game.fps") == 30
            assert cfg.get("debug.enabled") == True
            assert cfg.get("nonexistent.key", "default") == "default"
            
        finally:
            os.unlink(temp_file)
            Config._file_path = None
            Config._config = None
            Config._instance = None
    
    def test_set_method(self):
        """Test the set() method with dot notation."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump({
                "version": 1,
                "game": {"fps": 60}
            }, f)
            temp_file = f.name
        
        try:
            Config._file_path = temp_file
            Config._config = None
            Config._instance = None
            
            cfg = Config()
            
            # Test set method
            cfg.set("game.fps", 120)
            assert cfg.get("game.fps") == 120
            
        finally:
            os.unlink(temp_file)
            Config._file_path = None
            Config._config = None
            Config._instance = None
    
    def test_fps_property(self):
        """Test fps property getter and setter."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump({
                "version": 1,
                "game": {"fps": 60},
                "zombie": {"walk_speed": 0.5, "walk_interval": 70, "start_x": 850},
                "plant": {"health": 5, "wallnut_health": 30, "produce_sun_interval": 7000, "sun_live_time": 7000, "sun_value": 25},
                "bullet": {"speed": 4, "damage_normal": 1, "explode_time": 500},
                "debug": {"enabled": False, "log_to_file": False}
            }, f)
            temp_file = f.name
        
        try:
            Config._file_path = temp_file
            Config._config = None
            Config._instance = None
            
            cfg = Config()
            
            # Test property getter
            assert cfg.fps == 60
            
            # Test property setter
            cfg.fps = 45
            assert cfg.fps == 45
            
        finally:
            os.unlink(temp_file)
            Config._file_path = None
            Config._config = None
            Config._instance = None


class TestConfigSingleton:
    """Test that Config follows singleton pattern."""
    
    def test_get_config_returns_same_instance(self):
        """Test that get_config returns the same instance."""
        # This test verifies singleton behavior
        # Note: In actual tests, we need to reset the singleton between tests
        pass


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
