"""
Kernel Smoke Test
"""

import asyncio

from app.kernel.kernel import kernel
from app.kernel.models.task import Task


async def main():

    await kernel.initialize()

    tests = [
        "Hello Vikram",
        "search latest AI news",
        "run pwd",
        "code python hello world",
    ]

    print("=" * 60)
    print("VIKRAM AI KERNEL SMOKE TEST")
    print("=" * 60)

    for prompt in tests:

        print(f"\n>>> {prompt}")

        task = Task(prompt=prompt)

        result = await kernel.execute(task)

        print("Success :", result.success)
        print("Output  :", str(result.output)[:300])

    await kernel.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
