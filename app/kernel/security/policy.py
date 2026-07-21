"""
Kernel Security Policy
"""

from __future__ import annotations


class SecurityPolicy:

    BLOCKED = {
        "rm -rf /",
        "mkfs",
        "shutdown",
        "reboot",
        "poweroff",
    }

    def validate_terminal(self, command: str):

        command = command.strip().lower()

        for item in self.BLOCKED:
            if item in command:
                raise PermissionError(
                    f"Blocked command: {item}"
                )

        return command


security = SecurityPolicy()
