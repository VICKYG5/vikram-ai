"""
Kernel Logger
"""

from app.kernel.services.base import Service


class LoggerService(Service):

    name = "logger"

    async def log(self, message):

        print(message)


logger_service = LoggerService()
