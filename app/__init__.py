from fastapi import FastAPI

from app.core.module import get_module_manager

# old style
def import_modules(app: FastAPI):
    from app.modules.base import attach_module

    attach_module(app=app)

def init_app() -> FastAPI:
    app = FastAPI(title="app")
    import_modules(app)
    return app

# zumer style
def import_modules2(app: FastAPI):
    from app.modules.base import base_module
    module_manager = get_module_manager()
    module_manager.register(app, base_module)

def init_app2() -> FastAPI:
    app = FastAPI(title="app")
    import_modules2(app)
    return app