from abc import ABC, abstractmethod
from functools import lru_cache

from fastapi import APIRouter, FastAPI

from app.core import get_config_manager
from app.core.config import Config


class Module(ABC):
    def __init__(self, name: str, version: str, config: Config):
        self.name: str = name
        self.version: str = version
        self.routers: list[APIRouter] = []
        self.config: Config = config
        config_manager = get_config_manager()
        config_manager.register(self.name, self.config)

        self.setup_routers()
        self.setup_db()
        self.setup_services()

    @abstractmethod
    def setup_routers(self):
        pass

    @abstractmethod
    def setup_db(self):
        pass

    @abstractmethod
    def setup_services(self):
        pass


class ModuleManager:
    def __init__(self):
        self.modules: list[Module] = []

    def register(self, app: FastAPI, module: Module):
        self.modules.append(module)
        for router in module.routers:
            app.include_router(router)


module_manager = ModuleManager()


@lru_cache()
def get_module_manager(): # Можно отказаться от депенда фастапи и инициализировать в app/core/__init__.py
    """Dependency to get module manager"""
    return module_manager
