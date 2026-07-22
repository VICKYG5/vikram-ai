"""
Message normalization utilities.
"""

from __future__ import annotations


class MessageNormalizer:

    @staticmethod
    def normalize(messages: list) -> list[dict]:
        normalized = []

        for message in messages or []:
            normalized.append(
                {
                    "role": str(message.get("role", "user")),
                    "content": str(message.get("content", "")),
                }
            )

        return normalized

    @staticmethod
    def prompt(messages: list) -> str:
        parts = []

        for message in MessageNormalizer.normalize(messages):
            parts.append(
                f"{message['role'].upper()}:\n{message['content']}"
            )

        return "\n\n".join(parts)
