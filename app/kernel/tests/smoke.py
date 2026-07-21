"""
Kernel Smoke Test
"""

import asyncio

from app.kernel.kernel import kernel
from app.kernel.planner import Planner


async def main():

    planner = Planner()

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

        task = await planner.plan(prompt)

        print("Metadata   :", task.metadata)

        result = await kernel.execute(task)

        print("Success    :", result.success)
        print("Capability :", result.capability)
        print("Output     :", result.output)
        print("Error      :", result.error)
        print("Duration   :", result.duration_ms)

    await kernel.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
