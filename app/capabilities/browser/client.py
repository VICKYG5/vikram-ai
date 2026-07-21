"""
Browser Client
"""

class BrowserClient:

    async def search(self, query: str):

        return {
            "query": query,
            "results": [],
            "status": "not_implemented",
        }


browser_client = BrowserClient()
