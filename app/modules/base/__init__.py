from fastapi import FastAPI

from app.core import config_manager
from app.core.module import Module
from app.modules.base.config import BaseConfig
from app.modules.base.routers.react import router

# old style
__module_name__ = "base"
__module_version__ = "0.0.0.0"


def attach_module(app: FastAPI):
    config = BaseConfig()
    config_manager.register(__module_name__, config)
    app.include_router(router)

# dlya zumerov

class BaseModule(Module):
    def __init__(self, name: str, version: str, config: BaseConfig):
        super().__init__(name, version, config)

    ## Или так
    # def __init__(self):
    #     super().__init__("base", "0.0.0.0", BaseConfig())

    def setup_routers(self):
        self.routers.append(router)

    def setup_db(self):
        pass

    def setup_services(self):
        pass

base_config = BaseConfig()
base_module = BaseModule("base", "0.0.0.0", base_config)