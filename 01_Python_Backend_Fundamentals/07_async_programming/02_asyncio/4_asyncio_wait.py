"""
asyncio.wait() is a function that waits for multiple asynchronous tasks to complete based on a specified completion condition.

"""

import asyncio


async def download_file(file_name, delay):

    print(f"Downloading {file_name}...")

    await asyncio.sleep(delay)

    print(f"{file_name} downloaded!")

    return file_name


async def main():

    # Create asynchronous tasks
    task1 = asyncio.create_task(
        download_file("document.pdf", 3)
    )

    task2 = asyncio.create_task(
        download_file("image.png", 2)
    )

    task3 = asyncio.create_task(
        download_file("video.mp4", 5)
    )

    # Wait until the first task completes
    done, pending = await asyncio.wait(
        [task1, task2, task3],
        return_when=asyncio.FIRST_COMPLETED
    )

    print("\nCompleted tasks:")

    for task in done:
        print(task.result())

    print("\nPending tasks:")

    for task in pending:
        print(task.get_name(), task.done())

    # Wait for the remaining tasks to finish
    await asyncio.gather(*pending)


asyncio.run(main())
