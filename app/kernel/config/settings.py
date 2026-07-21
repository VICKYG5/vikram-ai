"""
Kernel Settings
"""

from dataclasses import dataclass


@dataclass
class KernelSettings:

    max_queue_size: int = 100

    terminal_timeout: int = 30

    max_memory_messages: int = 30

    enable_background_jobs: bool = True

    enable_browser: bool = True

    enable_terminal: bool = True

    enable_coding: bool = True


settings = KernelSettings()
