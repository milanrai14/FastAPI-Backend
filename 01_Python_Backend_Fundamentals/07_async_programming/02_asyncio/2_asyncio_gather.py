"""
asyncio.gather() is a function that runs multiple awaitable operations concurrently and collects their results in the order they were provided.

This is particularly useful when an AI application needs to retrieve information from multiple independent sources

"""

import asyncio
import time


async def task_one():

    print("Task One Started")

    await asyncio.sleep(3)

    print("Task One Completed")

    return "Result from Task One"


async def task_two():

    print("Task Two Started")

    await asyncio.sleep(2)

    print("Task Two Completed")

    return "Result from Task Two"


async def main():

    start = time.time()

    results = await asyncio.gather(
        task_one(),
        task_two()
    )

    print(results)

    end = time.time()

    print(f"Total time: {end - start:.2f} seconds")


asyncio.run(main())
