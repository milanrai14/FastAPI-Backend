"""
An asynchronous iterator is an object that produces values asynchronously, allowing a program to retrieve the next item without blocking the event loop.

Python provides:
- __aiter__(): Returns an asynchronous iterator.
- __anext__(): Retrieves the next item asynchronously.
- async for: Iterates over asynchronous data.

"""

import asyncio


class DocumentProcessor:

    def __init__(self, documents):

        self.documents = documents

        self.index = 0

    def __aiter__(self):

        return self

    async def __anext__(self):

        if self.index >= len(self.documents):

            raise StopAsyncIteration

        await asyncio.sleep(1)

        document = self.documents[self.index]

        self.index += 1

        return document


async def main():

    documents = [
        "document_1.pdf",
        "document_2.pdf",
        "document_3.pdf"
    ]

    processor = DocumentProcessor(documents)

    async for document in processor:

        print(f"Processing: {document}")


asyncio.run(main())
