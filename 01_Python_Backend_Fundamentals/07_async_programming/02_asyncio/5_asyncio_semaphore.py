"""
A semaphore is an asynchronous synchronization mechanism that limits how many tasks can access a particular resource simultaneously.

For example, suppose your AI application needs to send 100 requests to an LLM API. Sending all 100 requests simultaneously may exceed API rate limits.

A semaphore helps control the number of concurrent requests.
"""
"""
semaphore = asyncio.Semaphore(3)

async with semaphore:
    # Execute operation
    pass
"""

import asyncio


# Create a semaphore allowing 3 concurrent tasks
semaphore = asyncio.Semaphore(3)


async def process_request(request_id):

    async with semaphore:

        print(f"Request {request_id} started")

        await asyncio.sleep(2)

        print(f"Request {request_id} completed")


async def main():

    tasks = []

    # Create 10 requests
    for request_id in range(1, 11):

        task = asyncio.create_task(
            process_request(request_id)
        )

        tasks.append(task)

    # Wait for all requests
    await asyncio.gather(*tasks)


asyncio.run(main())
