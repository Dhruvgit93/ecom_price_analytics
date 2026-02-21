import json
from playwright.async_api import async_playwright
from app.scraper.base import BaseScraper

class AmazonScraper(BaseScraper):
    async def scrape(self, keyword, limit, proxy):
        products = []
        search_url = f"https://www.amazon.com/s?k={keyword.replace(' ', '+')}"
        playwright_kwargs = {"headless": True}
        if proxy:
            playwright_kwargs["proxy"] = {"server": proxy}
        async with async_playwright() as p:
            browser = await p.chromium.launch(**playwright_kwargs)
            page = await browser.new_page()
            await page.goto(search_url)
            await page.wait_for_selector("div.s-main-slot")
            items = await page.query_selector_all("div.s-main-slot div[data-component-type='s-search-result']")
            for idx, item in enumerate(items):
                if idx >= limit:
                    break
                title = await item.query_selector_eval("h2", "el => el.innerText") if await item.query_selector("h2") else "N/A"
                price_whole = await item.query_selector_eval("span.a-price-whole", "el => el.innerText") if await item.query_selector("span.a-price-whole") else None
                price_fraction = await item.query_selector_eval("span.a-price-fraction", "el => el.innerText") if await item.query_selector("span.a-price-fraction") else None
                price = f"{price_whole}.{price_fraction}" if price_whole and price_fraction else "N/A"
                rating = await item.query_selector_eval("span.a-icon-alt", "el => el.innerText") if await item.query_selector("span.a-icon-alt") else "N/A"
                products.append({
                    "title": title.strip(),
                    "price": price.strip() if isinstance(price, str) else price,
                    "rating": rating.strip() if isinstance(rating, str) else rating,
                    "platform": "Amazon"
                })
            await browser.close()
        return products

async def amazon_scraper(keyword: str, limit: int, proxy=None):
    yield json.dumps({"type": "status", "step": "Initializing Amazon Scraper"})
    yield json.dumps({"type": "status", "step": "Launching Browser"})
    scraper = AmazonScraper()
    try:
        products = await scraper.scrape(keyword, limit, proxy)
        for product in products:
            yield json.dumps({"type": "product", "data": product})
        yield json.dumps({"type": "completed"})
    except Exception as e:
        yield json.dumps({"type": "error", "message": str(e)})
