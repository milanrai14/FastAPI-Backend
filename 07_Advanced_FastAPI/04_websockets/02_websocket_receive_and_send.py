"""
WebSocket Receive and Send refers to the process of continuously exchanging
messages between a client and a server through an establish websocket connection.

Unlike the basic WebSocket example, this example uses a loop to receive and send
multiple messages without reconnecting.
"""
from fastapi import FastAPI, WebSocket

app = FastAPI(title="WebSocket Receive and Send")

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):

    await websocket.accept()

    await websocket.send_text("Welcome! Start sending messages.")

    while True:

        message = await websocket.receive_text()

        print(f"Client: {message}")

        response = f"Server received your message: {message}"

        await websocket.send_text(response)