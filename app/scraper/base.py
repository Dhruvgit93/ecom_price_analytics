class BaseScraper:
    async def scrape(self, keyword: str, limit: int):
        raise NotImplementedError
