"""
A coroutine is a special asynchronous function that can suspend its execution at an await expression and resume later when the awaited operation is ready

Coroutines are the fundamental building blocks of asynchronous programming in Python.
"""

import asyncio

async def fetch_data(): 
    print("Fetching data...")

    await asyncio.sleep(2)

    return {
        "Name": "Milan", 
        "role": "AI Engineer"
    }
async def main():
    #Creating a coroutine object
    result = fetch_data()
    print(result)

    #Executing the coroutine 
    data = await result
    print(data)

asyncio.run(main())