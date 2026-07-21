"""
Browser Reader
Downloads a web page and extracts clean text.
"""

from __future__ import annotations

import re

import httpx
from bs4 import BeautifulSoup


class BrowserReader:
    def __init__(self, timeout: int = 20):
        self.timeout = timeout

    async def fetch(self, url: str):
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/126.0 Safari/537.36"
            )
        }

        async with httpx.AsyncClient(
            timeout=self.timeout,
            follow_redirects=True,
            headers=headers,
        ) as client:

            response = await client.get(url)
            response.raise_for_status()

        return response.text

    async def read(self, url: str):
        html = await self.fetch(url)

        soup = BeautifulSoup(html, "lxml")

        for tag in soup(
            [
                "script",
                "style",
                "noscript",
                "svg",
                "footer",
                "header",
                "nav",
                "aside",
                "form",
            ]
        ):
            tag.decompose()

        title = ""

        if soup.title:
            title = soup.title.get_text(" ", strip=True)

        text = soup.get_text("\n")

        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        clean = "\n".join(lines)

        clean = re.sub(r"\n{3,}", "\n\n", clean)

        return {
            "url": url,
            "title": title,
            "content": clean,
            "length": len(clean),
        }


browser_reader = BrowserReader()
