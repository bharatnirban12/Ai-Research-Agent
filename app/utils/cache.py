class SimpleCache:
    def __init__(self):
        self.store = {}

    def get(self, key: str):
        return self.store.get(key.lower())

    def set(self, key: str, value):
        self.store[key.lower()] = value

    def exists(self, key: str) -> bool:
        return key.lower() in self.store


# Global cache instance
cache = SimpleCache()