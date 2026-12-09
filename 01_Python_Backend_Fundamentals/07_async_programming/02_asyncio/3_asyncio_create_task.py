"""
asyncio.create_task() schedules a coroutine to run as an asyncio task in the event loop.

Unlike directly awaiting a coroutine, it allows the task to begin running while the current coroutine continues with other work.

"""

import asyncio


async def download_file():

    print("Downloading file...")

    await asyncio.sleep(3)

    print("File downloaded")


async def process_file():

    print("Processing another file...")

    await asyncio.sleep(2)

    print("File processed")


async def main():

    task1 = asyncio.create_task(download_file())

    task2 = asyncio.create_task(process_file())

    print("Both tasks scheduled")

    await task1
    await task2


asyncio.run(main())
