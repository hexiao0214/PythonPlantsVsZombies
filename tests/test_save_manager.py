"""
Tests for SaveManager class.
"""
import os
import sys
import json
import tempfile
import pytest

# Add source to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

# Reset singleton before importing
from save_manager import SaveManager
SaveManager.reset_for_testing()


class TestSaveManager:
    """Test cases for SaveManager class."""
    
    @pytest.fixture(autouse=True)
    def setup_temp_file(self):
        """Setup temporary save file for each test."""
        # Reset singleton before each test
        SaveManager.reset_for_testing()
        
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
        self.temp_file.write(json.dumps({
            "version": 1,
            "current_user": "testuser",
            "users": {
                "testuser": {
                    "current_level": 1,
                    "total_play_time": 0,
                    "last_played": None
                }
            }
        }))
        self.temp_file.close()
        
        # Override the save file path
        SaveManager._file_path = self.temp_file.name
        
        yield
        
        # Cleanup
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
        SaveManager.reset_for_testing()
    
    def test_load(self):
        """Test loading save data."""
        SaveManager.load()
        data = SaveManager._data
        
        assert data is not None
        assert data["version"] == 1
        assert data["current_user"] == "testuser"
        assert "testuser" in data["users"]
    
    def test_get_current_level(self):
        """Test getting current level."""
        SaveManager.load()
        level = SaveManager.get_current_level()
        
        assert level == 1
    
    def test_save_level(self):
        """Test saving level progress."""
        SaveManager.load()
        
        # Save a new level
        SaveManager.save_level(3)
        
        # Verify level was saved
        assert SaveManager.get_current_level() == 3
    
    def test_add_user(self):
        """Test adding a new user."""
        SaveManager.load()
        
        # Add new user
        SaveManager.add_user("player2")
        
        # Verify user was added
        users = SaveManager.get_all_users()
        assert "player2" in users
    
    def test_switch_user(self):
        """Test switching between users."""
        SaveManager.load()
        
        # Add and switch to new user
        SaveManager.add_user("player2")
        SaveManager.switch_user("player2")
        
        # Verify switch
        assert SaveManager.get_current_username() == "player2"
    
    def test_get_all_users(self):
        """Test getting all users."""
        SaveManager.load()
        
        users = SaveManager.get_all_users()
        
        assert isinstance(users, list)
        assert "testuser" in users
    
    def test_get_current_user(self):
        """Test getting current user data."""
        SaveManager.load()
        
        user_data = SaveManager.get_current_user()
        
        assert "current_level" in user_data
        assert "total_play_time" in user_data
        assert user_data["current_level"] == 1


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
