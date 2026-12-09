"""
Asynchronous Programming is a programming approach that allows a program to suspend an operation while waiting for an I/O task
and execute other availabe operations without blocking the entire event loop.

It is particullarly useful for network requests, database queries, API Communication and AI application
"""

import asyncio
import time

# first asynchronous task
async def task_one(): 
    print("Task one Started.")

    await asyncio.sleep(3)

    print("Task One Completed.")


# Second asynchronous task
async def task_two():
    print("Task Two Started")

    await asyncio.sleep(2)

    print("Task Two Completed")


async def main(): 
    start = time.time()

    await task_one()
    await task_two()
    end = time.time()

    print(f"Total time: {end - start:.2f} seconds")

asyncio.run(main())