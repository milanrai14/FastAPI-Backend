"""
An asynchronous timeout is a mechanism that limits the maximum duration an asynchronous operation is allowed to run.

It prevents an application from waiting indefinitely for an unresponsive API, database, or external service.

Python provides asyncio.timeout() and asyncio.wait_for().
"""

import asyncio


async def fetch_data():

    print("Fetching data...")

    await asyncio.sleep(5)

    return "Data fetched successfully"


async def main():

    try:

        # Allow a maximum of 3 seconds
        async with asyncio.timeout(3):

            result = await fetch_data()

            print(result)

    except TimeoutError:

        print("Request timed out!")


asyncio.run(main())
