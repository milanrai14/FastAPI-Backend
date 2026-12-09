"""
asyncio.sleep() is an asynchronous function that suspends the execution of the current coroutine for a specified duration without blocking the event loop.
"""

import asyncio


async def task_one():

    print("Task One Started")

    await asyncio.sleep(3)

    print("Task One Completed")


async def main():

    await task_one()


asyncio.run(main())
