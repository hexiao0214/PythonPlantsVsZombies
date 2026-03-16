"""
Tests for explosion plants configuration.
"""
import os
import sys
import json
import tempfile
import pytest

# Add source to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))


class TestExplosionPlantsConfig:
    """Test cases for explosion plants configuration."""
    
    @pytest.fixture(autouse=True)
    def setup_temp_config(self):
        """Setup temporary config file for each test."""
        from config import Config
        Config._data = None
        Config._instance = None
        Config._file_path = None
        
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
        self.temp_file.write(json.dumps({
            "version": 1,
            "game": {"fps": 60, "screen_width": 800, "screen_height": 600},
            "zombie": {"walk_speed": 0.5, "walk_interval": 70, "start_x": 850, "losthead_survival_time": 3000},
            "plant": {
                "health": 5,
                "wallnut_health": 30,
                "produce_sun_interval": 7000,
                "sun_live_time": 7000,
                "sun_value": 25,
                "cherrybomb": {"explode_y_range": 1, "explode_x_range": 3},
                "jalapeno": {"explode_y_range": 0, "explode_x_range": 5},
                "potatomine": {"explode_x_range": 1}
            },
            "bullet": {"speed": 4, "damage_normal": 1, "explode_time": 500},
            "debug": {"enabled": False, "log_to_file": False}
        }))
        self.temp_file.close()
        
        Config._file_path = self.temp_file.name
        
        yield
        
        # Cleanup
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
        Config._data = None
        Config._instance = None
        Config._file_path = None
    
    def test_cherrybomb_config(self):
        """Test CherryBomb explosion range from config."""
        from config import Config
        Config._data = None
        cfg = Config()
        
        # Test default values from config
        assert cfg.cherrybomb_explode_y_range == 1
        assert cfg.cherrybomb_explode_x_range == 3
    
    def test_jalapeno_config(self):
        """Test Jalapeno explosion range from config."""
        from config import Config
        Config._data = None
        cfg = Config()
        
        assert cfg.jalapeno_explode_y_range == 0
        assert cfg.jalapeno_explode_x_range == 5
    
    def test_potatomine_config(self):
        """Test PotatoMine explosion range from config."""
        from config import Config
        Config._data = None
        cfg = Config()
        
        assert cfg.potatomine_explode_x_range == 1
    
    def test_custom_explosion_range(self):
        """Test custom explosion range values."""
        from config import Config
        
        # Modify config
        cfg = Config()
        cfg.set("plant.cherrybomb.explode_x_range", 5)
        cfg.set("plant.jalapeno.explode_y_range", 2)
        
        assert cfg.cherrybomb_explode_x_range == 5
        assert cfg.jalapeno_explode_y_range == 2
    
    def test_explosion_range_calculation(self):
        """Test explosion range calculation with GRID_X_SIZE."""
        from config import Config
        from constants import GRID_X_SIZE
        
        Config._data = None
        cfg = Config()
        
        # CherryBomb: 3 grids = 80 * 3 = 240 pixels
        assert cfg.cherrybomb_explode_x_range * GRID_X_SIZE == 240
        
        # Jalapeno: 5 grids = 80 * 5 = 400 pixels
        assert cfg.jalapeno_explode_x_range * GRID_X_SIZE == 400
        
        # PotatoMine: 1 grid = 80 * 1 = 80 pixels
        assert cfg.potatomine_explode_x_range * GRID_X_SIZE == 80


class TestExplosionPlantsDefaults:
    """Test default explosion plant configuration values."""
    
    @pytest.fixture(autouse=True)
    def setup_default_config(self):
        """Setup default config."""
        from config import Config
        Config._data = None
        Config._instance = None
        Config._file_path = None
        
        yield
        
        Config._data = None
        Config._instance = None
        Config._file_path = None
    
    def test_default_cherrybomb(self):
        """Test CherryBomb default values."""
        from config import Config
        Config._data = None
        cfg = Config()
        
        # Should have default values
        assert cfg.cherrybomb_explode_y_range == 1
        assert cfg.cherrybomb_explode_x_range == 3
    
    def test_default_jalapeno(self):
        """Test Jalapeno default values."""
        from config import Config
        Config._data = None
        cfg = Config()
        
        assert cfg.jalapeno_explode_y_range == 0
        assert cfg.jalapeno_explode_x_range == 5
    
    def test_default_potatomine(self):
        """Test PotatoMine default values."""
        from config import Config
        Config._data = None
        cfg = Config()
        
        assert cfg.potatomine_explode_x_range == 1


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
