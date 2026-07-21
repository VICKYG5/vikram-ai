"""
Kernel CLI
"""

import json
import sys

from app.kernel.cli.commands import COMMANDS


def main():

    if len(sys.argv) < 2:
        print("Available:", ", ".join(COMMANDS))
        return

    cmd = sys.argv[1]

    if cmd not in COMMANDS:
        print("Unknown command")
        return

    result = COMMANDS[cmd]()

    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
