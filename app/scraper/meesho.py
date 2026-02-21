from playwright.async_api import async_playwright
import json
from app.scraper.base import BaseScraper


class MeeshoScraper(BaseScraper):

    async def scrape(self, keyword, limit, proxy=None):

        search_url = f"https://www.meesho.com/search?q={keyword.replace(' ', '%20')}"

        async with async_playwright() as p:

            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context()
            page = await context.new_page()

            await page.goto(search_url, timeout=60000)

            # Wait for product links
            await page.wait_for_selector('a[href*="/p/"]', timeout=30000)

            collected = 0
            seen_links = set()

            while collected < limit:

                products = await page.locator('a[href*="/p/"]').all()

                for product in products:

                    link = await product.get_attribute("href")

                    if not link or link in seen_links:
                        continue

                    seen_links.add(link)

                    # Locators are synchronous; only await their methods
                    title_el = product.locator("p").first
                    price_el = product.locator("h5").first
                    rating_el = product.locator("span[label]").first

                    # Extract text with null checks
                    title = await title_el.inner_text() if title_el else "N/A"
                    price = await price_el.inner_text() if price_el else "N/A"
                    rating = await rating_el.inner_text() if rating_el else "N/A"

                    yield {
                        "title": title.strip(),
                        "price": price.strip(),
                        "rating": rating.strip(),
                        "url": f"https://www.meesho.com{link}",
                        "platform": "Meesho"
                    }

                    collected += 1

                    if collected >= limit:
                        break

                # Scroll to load more (important for virtualized list)
                await page.mouse.wheel(0, 4000)
                await page.wait_for_timeout(2000)

            await browser.close()

async def meesho_scraper(keyword: str, limit: int, proxy=None):
    yield json.dumps({"type": "status", "step": "Initializing Meesho Scraper"})
    yield json.dumps({"type": "status", "step": "Launching Browser"})
    scraper = MeeshoScraper()
    try:
        async for product in scraper.scrape(keyword, limit, proxy):
            yield json.dumps({"type": "product", "data": product})
        yield json.dumps({"type": "completed"})
    except Exception as e:
        yield json.dumps({"type": "error", "message": str(e)})