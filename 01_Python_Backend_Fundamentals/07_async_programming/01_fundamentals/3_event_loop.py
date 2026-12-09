"""
An event loop is the central mechanism of Python's asyncronous programming that manages and schedules coroutine and asyncronous tasks.

It determines which task can execute, which task must wait,and when a suspended task can resume.
"""

import asyncio

async def fetch_data(): 

    print("Fetching data....")
    await asyncio.sleep(2)
    print("Data Fetched successfully.")

async def main(): 
    print("Main function started")

    await fetch_data()
    print("Main Function completed.")

asyncio.run(main())
