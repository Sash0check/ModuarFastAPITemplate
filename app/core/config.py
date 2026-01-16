class Config:
    def __init__(self):
        pass


class ConfigManager:
    def __init__(self):
        self.configs: dict[str, Config] = {}

    def register(self, name, config: Config):
        self.configs[name] = config

    def remove(self):
        pass

    def get(self, name):
        return self.configs[name]