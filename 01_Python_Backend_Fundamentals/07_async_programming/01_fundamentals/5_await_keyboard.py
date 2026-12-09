"""
The await keyboard is used inside an asynchronous function to pause the current coroutine until an awaitable operation completes.

It allows the event loop to execute other available tasks while the current coroutine waits.
"""

import asyncio


async def download_document():

    print("Downloading document...")

    await asyncio.sleep(3)

    return "Document downloaded successfully"


async def process_document():

    print("Processing document...")

    await asyncio.sleep(2)

    return "Document processed successfully"


async def main():

    download_result = await download_document()

    print(download_result)

    process_result = await process_document()

    print(process_result)


asyncio.run(main())
