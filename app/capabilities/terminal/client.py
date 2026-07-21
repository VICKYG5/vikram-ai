"""
Terminal Client
"""

from __future__ import annotations

import asyncio


class TerminalClient:

    async def run(self, command: str, timeout: int = 30):

        process = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        try:

            stdout, stderr = await asyncio.wait_for(
                process.communicate(),
                timeout=timeout,
            )

            return {
                "returncode": process.returncode,
                "stdout": stdout.decode().strip(),
                "stderr": stderr.decode().strip(),
            }

        except asyncio.TimeoutError:

            process.kill()

            return {
                "returncode": -1,
                "stdout": "",
                "stderr": "Command timed out.",
            }


terminal_client = TerminalClient()
