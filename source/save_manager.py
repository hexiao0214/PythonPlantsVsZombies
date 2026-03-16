__author__ = 'marble_xu'

import json
import os
from datetime import datetime


class SaveManager:
    """Manage game save data for multiple users."""
    
    SAVE_FILE = "save_data.json"
    VERSION = 1
    DEFAULT_USER = "user1"
    
    _data = None
    _file_path = None
    
    @staticmethod
    def reset_for_testing():
        """Reset singleton state for testing purposes."""
        SaveManager._data = None
        SaveManager._file_path = None
    
    @staticmethod
    def _get_save_path():
        """Get the full path to the save file."""
        if SaveManager._file_path:
            return SaveManager._file_path
        return os.path.join(os.path.dirname(__file__), "..", SaveManager.SAVE_FILE)
    
    @staticmethod
    def _get_default_user_data():
        """Create default user data structure."""
        return {
            "current_level": 1,
            "total_play_time": 0,
            "last_played": None
        }
    
    @staticmethod
    def load():
        """Load all save data from file.
        
        Returns:
            dict: The complete save data dictionary.
        """
        save_path = SaveManager._get_save_path()
        
        try:
            if os.path.exists(save_path):
                with open(save_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Version check - migrate if needed
                if data.get("version", 1) < SaveManager.VERSION:
                    data = SaveManager._migrate(data)
                
                # Ensure current_user exists
                if "current_user" not in data:
                    data["current_user"] = SaveManager.DEFAULT_USER
                
                # Ensure users dict exists
                if "users" not in data:
                    data["users"] = {SaveManager.DEFAULT_USER: SaveManager._get_default_user_data()}
                
                # Ensure current user exists
                if data["current_user"] not in data["users"]:
                    data["users"][data["current_user"]] = SaveManager._get_default_user_data()
                
                SaveManager._data = data
                return data
            else:
                # Create new save file with defaults
                SaveManager._data = {
                    "version": SaveManager.VERSION,
                    "current_user": SaveManager.DEFAULT_USER,
                    "users": {
                        SaveManager.DEFAULT_USER: SaveManager._get_default_user_data()
                    }
                }
                SaveManager.save_to_file()
                return SaveManager._data
                
        except (json.JSONDecodeError, IOError) as e:
            # If load fails, return default data
            SaveManager._data = {
                "version": SaveManager.VERSION,
                "current_user": SaveManager.DEFAULT_USER,
                "users": {
                    SaveManager.DEFAULT_USER: SaveManager._get_default_user_data()
                }
            }
            return SaveManager._data
    
    @staticmethod
    def _migrate(data):
        """Migrate old save data to new version."""
        # Currently no migration needed
        data["version"] = SaveManager.VERSION
        return data
    
    @staticmethod
    def save_to_file():
        """Save current data to file."""
        if SaveManager._data is None:
            return
            
        save_path = SaveManager._get_save_path()
        try:
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(SaveManager._data, f, indent=4, ensure_ascii=False)
        except IOError:
            pass  # Silently fail if unable to save
    
    @staticmethod
    def save_level(level_num: int):
        """Save the current level progress for the current user.
        
        Args:
            level_num: The current level number to save.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        current_user = SaveManager._data["current_user"]
        SaveManager._data["users"][current_user]["current_level"] = level_num
        SaveManager._data["users"][current_user]["last_played"] = datetime.now().isoformat()
        
        SaveManager.save_to_file()
    
    @staticmethod
    def add_user(username: str):
        """Add a new user with default data.
        
        Args:
            username: The name of the new user.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        if username not in SaveManager._data["users"]:
            SaveManager._data["users"][username] = SaveManager._get_default_user_data()
            SaveManager.save_to_file()
    
    @staticmethod
    def switch_user(username: str):
        """Switch to a different user.
        
        Args:
            username: The name of the user to switch to.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        # Create user if doesn't exist
        if username not in SaveManager._data["users"]:
            SaveManager._data["users"][username] = SaveManager._get_default_user_data()
        
        SaveManager._data["current_user"] = username
        SaveManager.save_to_file()
    
    @staticmethod
    def get_current_user():
        """Get the current user's save data.
        
        Returns:
            dict: The current user's data, or default if not found.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        current_user = SaveManager._data["current_user"]
        return SaveManager._data["users"].get(current_user, SaveManager._get_default_user_data())
    
    @staticmethod
    def get_current_level():
        """Get the current level for the current user.
        
        Returns:
            int: The current level number.
        """
        user_data = SaveManager.get_current_user()
        return user_data.get("current_level", 1)
    
    @staticmethod
    def get_current_username():
        """Get the current user's name.
        
        Returns:
            str: The current user's name.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        return SaveManager._data.get("current_user", SaveManager.DEFAULT_USER)
    
    @staticmethod
    def get_all_users():
        """Get list of all usernames.
        
        Returns:
            list: List of user names.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        return list(SaveManager._data["users"].keys())
    
    @staticmethod
    def update_play_time(additional_seconds: int):
        """Update total play time for current user.
        
        Args:
            additional_seconds: Seconds to add to total play time.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        current_user = SaveManager._data["current_user"]
        current_time = SaveManager._data["users"][current_user].get("total_play_time", 0)
        SaveManager._data["users"][current_user]["total_play_time"] = current_time + additional_seconds
        SaveManager.save_to_file()
    
    @staticmethod
    def delete_user(username: str):
        """Delete a user and their save data.
        
        Args:
            username: The name of the user to delete.
        """
        if SaveManager._data is None:
            SaveManager.load()
        
        # Don't delete if it's the last user
        if len(SaveManager._data["users"]) <= 1:
            return
        
        if username in SaveManager._data["users"]:
            del SaveManager._data["users"][username]
            
            # If deleted current user, switch to first available
            if SaveManager._data["current_user"] == username:
                SaveManager._data["current_user"] = list(SaveManager._data["users"].keys())[0]
            
            SaveManager.save_to_file()
