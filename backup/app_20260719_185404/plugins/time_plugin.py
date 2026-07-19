from datetime import datetime

from app.plugins.base import BasePlugin


class TimePlugin(BasePlugin):

    name = "time"
    description = "Current date and time"

    async def run(self, **kwargs):
        return datetime.now().strftime("%d-%m-%Y %H:%M:%S")
