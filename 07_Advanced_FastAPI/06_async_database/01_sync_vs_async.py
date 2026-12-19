"""
Synchronous execution means one operation must finish before the next operation starts.

Asynchronous execution allows other tasks to run while waiting for an operation to complete.
"""
import time

def get_user():
    print("Fetching user...")
    time.sleep(3)
    print("User fetched!")

def get_product():
    print("Fetching product...")
    time.sleep(2)
    print("Product fetched!")

# get_user()
# get_product()

import asyncio

async def get_user():
    print("Fetching user...")
    await asyncio.sleep(3)
    print("User fetched!")

async def get_product():
    print("Fetching product...")
    await asyncio.sleep(2)
    print("Product fetched!")

async def main():
    await asyncio.gather(
        get_user(),
        get_product()
    )

asyncio.run(main())