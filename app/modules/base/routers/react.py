from fastapi import APIRouter, Depends

from app.core.module import get_module_manager, ModuleManager
from app.core import ConfigManager, get_config_manager

router = APIRouter(prefix="/react", tags=["react"])


@router.get("/")
async def index(
    config_manager: ConfigManager = Depends(get_config_manager),
    module_manager: ModuleManager = Depends(get_module_manager),
):
    print(config_manager.configs)
    print(module_manager.modules)
    return 123