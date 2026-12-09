"""
An asynchronous context manager is an object that manages resources that require asynchronous setup and cleanup.

It uses:
- async with: Enters an asynchronous context.
- __aenter__(): Performs asynchronous resource initialization.
- __aexit__(): Performs asynchronous cleanup.
It is especially useful for managing HTTP sessions, database connections, and streaming resources.
"""

import asyncio


class DatabaseConnection:

    async def __aenter__(self):

        print("Connecting to database...")

        await asyncio.sleep(1)

        print("Database connected")

        return self

    async def __aexit__(
        self,
        exc_type,
        exc_value,
        traceback
    ):

        print("Closing database connection...")

        await asyncio.sleep(1)

        print("Database connection closed")


async def main():

    async with DatabaseConnection():

        print("Executing database query...")

        await asyncio.sleep(2)

        print("Query completed")


asyncio.run(main())
