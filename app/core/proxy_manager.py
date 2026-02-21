import random
from app.core.config import settings

class ProxyManager:
    def __init__(self):
        self.proxies = [p for p in settings.PROXY_LIST if p]

    def get_proxy(self):
        if not self.proxies:
            return None
        return random.choice(self.proxies)
