import asyncio

from app.browser.manager import browser_manager


async def main():
    result = await browser_manager.search("OpenAI")

    print("Total:", result.total_results)

    for item in result.top(5):
        print("-" * 60)
        print(item.source.title)
        print(item.source.url)


asyncio.run(main())
