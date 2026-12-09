"""
Asynchronous exception handling is the process of managing errors that occur during asynchronous operations.

Python uses the same exception-handling keywords as synchronous programming:
- try
- except
- else
- finally
- raise
However, they are used with asynchronous operations to handle errors without disrupting the entire application unnecessarily
"""

import asyncio


async def fetch_data():

    print("Fetching data...")

    await asyncio.sleep(2)

    raise ValueError("Unable to fetch data")


async def main():

    try:

        result = await fetch_data()

        print(result)

    except ValueError as error:

        print(f"Error occurred: {error}")

    except Exception as error:

        print(f"Unexpected error: {error}")

    else:

        print("Operation completed successfully")

    finally:

        print("Fetch operation finished")


asyncio.run(main())
