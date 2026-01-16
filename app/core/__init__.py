from functools import lru_cache

from app.core.config import ConfigManager

config_manager = ConfigManager()

@lru_cache()
def get_config_manager():
    """Dependency to get config manager"""
    return config_manager
