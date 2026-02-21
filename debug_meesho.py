import asyncio
from playwright.async_api import async_playwright


async def debug():

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,   # 👈 IMPORTANT
            slow_mo=300       # 👈 Slow down actions so you can see
        )

        context = await browser.new_context()
        page = await context.new_page()

        url = "https://www.meesho.com/search?q=toy"
        await page.goto(url)

        # Wait so you can inspect manually
        await page.wait_for_timeout(600000)  # 60 seconds

        await browser.close()


asyncio.run(debug())
