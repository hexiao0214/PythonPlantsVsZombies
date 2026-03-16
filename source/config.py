__author__ = 'marble_xu'

import os
import json


class Config:
    """Global configuration manager with cold load support."""
    
    CONFIG_FILE = "config.json"
    _instance = None
    _config = None
    _file_path = None
    
    # Default configuration values
    DEFAULT_CONFIG = {
        "version": 1,
        "game": {
            "fps": 60,
            "screen_width": 800,
            "screen_height": 600
        },
        "zombie": {
            "walk_speed": 0.5,
            "walk_interval": 70,
            "start_x": 850,
            "losthead_survival_time": 3000
        },
        "plant": {
            "health": 5,
            "wallnut_health": 30,
            "produce_sun_interval": 7000,
            "sun_live_time": 7000,
            "sun_value": 25,
            "cherrybomb": {
                "explode_y_range": 1,
                "explode_x_range": 3
            },
            "jalapeno": {
                "explode_y_range": 0,
                "explode_x_range": 5
            },
            "potatomine": {
                "explode_x_range": 1
            }
        },
        "bullet": {
            "speed": 4,
            "damage_normal": 1,
            "explode_time": 500
        },
        "debug": {
            "enabled": False,
            "log_to_file": False
        }
    }
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._config is None:
            self._load()
    
    def _get_config_path(self):
        """Get the full path to the config file."""
        if self._file_path is None:
            # Config file is in the project root (same level as main.py)
            base_dir = os.path.dirname(os.path.dirname(__file__))
            self._file_path = os.path.join(base_dir, self.CONFIG_FILE)
        return self._file_path
    
    def _load(self):
        """Load configuration from file or use defaults."""
        config_path = self._get_config_path()
        
        try:
            if os.path.exists(config_path):
                with open(config_path, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                
                # Merge with defaults (ensures all keys exist)
                self._config = self._merge_defaults(loaded_config)
                
                # Check version for future migration
                if self._config.get("version", 1) < self.DEFAULT_CONFIG["version"]:
                    self._config = self._migrate(self._config)
            else:
                # Create default config file
                self._config = self.DEFAULT_CONFIG.copy()
                self.save()
        except (json.JSONDecodeError, IOError):
            self._config = self.DEFAULT_CONFIG.copy()
    
    def _merge_defaults(self, loaded_config):
        """Merge loaded config with defaults to ensure all keys exist."""
        merged = self.DEFAULT_CONFIG.copy()
        
        def merge_dict(base, loaded):
            for key, value in loaded.items():
                if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                    merge_dict(base[key], value)
                else:
                    base[key] = value
        
        merge_dict(merged, loaded_config)
        return merged
    
    def _migrate(self, config):
        """Migrate old config to new version."""
        # Currently no migration needed
        config["version"] = self.DEFAULT_CONFIG["version"]
        return config
    
    def save(self):
        """Save current configuration to file."""
        config_path = self._get_config_path()
        try:
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(self._config, f, indent=4, ensure_ascii=False)
        except IOError:
            pass
    
    def reload(self):
        """Reload configuration from file (cold load)."""
        self._load()
    
    def get(self, key_path, default=None):
        """Get config value by dot-separated path.
        
        Args:
            key_path: Dot-separated path, e.g., "game.fps"
            default: Default value if key not found
            
        Returns:
            The configuration value or default
        """
        keys = key_path.split('.')
        value = self._config
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        
        return value
    
    def set(self, key_path, value):
        """Set config value by dot-separated path.
        
        Args:
            key_path: Dot-separated path, e.g., "game.fps"
            value: Value to set
        """
        keys = key_path.split('.')
        config = self._config
        
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]
        
        config[keys[-1]] = value
    
    # Convenience properties for common settings
    @property
    def fps(self):
        return self._config["game"]["fps"]
    
    @fps.setter
    def fps(self, value):
        self._config["game"]["fps"] = value
    
    @property
    def screen_width(self):
        return self._config["game"]["screen_width"]
    
    @property
    def screen_height(self):
        return self._config["game"]["screen_height"]
    
    @property
    def zombie_walk_interval(self):
        return self._config["zombie"]["walk_interval"]
    
    @property
    def zombie_start_x(self):
        return self._config["zombie"]["start_x"]
    
    @property
    def losthead_survival_time(self):
        return self._config["zombie"]["losthead_survival_time"]
    
    @property
    def plant_health(self):
        return self._config["plant"]["health"]
    
    @property
    def produce_sun_interval(self):
        return self._config["plant"]["produce_sun_interval"]
    
    @property
    def sun_value(self):
        return self._config["plant"]["sun_value"]
    
    # CherryBomb explosion range (in grid units)
    @property
    def cherrybomb_explode_y_range(self):
        return self._config["plant"]["cherrybomb"]["explode_y_range"]
    
    @property
    def cherrybomb_explode_x_range(self):
        return self._config["plant"]["cherrybomb"]["explode_x_range"]
    
    # Jalapeno explosion range (in grid units)
    @property
    def jalapeno_explode_y_range(self):
        return self._config["plant"]["jalapeno"]["explode_y_range"]
    
    @property
    def jalapeno_explode_x_range(self):
        return self._config["plant"]["jalapeno"]["explode_x_range"]
    
    # PotatoMine explosion range (in grid units)
    @property
    def potatomine_explode_x_range(self):
        return self._config["plant"]["potatomine"]["explode_x_range"]
    
    @property
    def bullet_speed(self):
        return self._config["bullet"]["speed"]
    
    @property
    def bullet_damage(self):
        return self._config["bullet"]["damage_normal"]
    
    @property
    def debug_enabled(self):
        return self._config["debug"]["enabled"]


# Singleton instance accessor
_config = None


def get_config():
    """Get the global Config instance."""
    global _config
    if _config is None:
        _config = Config()
    return _config


def reload_config():
    """Reload configuration from file (for cold load)."""
    global _config
    if _config is not None:
        _config.reload()
