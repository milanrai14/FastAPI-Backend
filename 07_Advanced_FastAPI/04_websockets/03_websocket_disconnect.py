"""
WebSocket Disconnect refers to the process of detecting and handling situations where
a WebSocket connection is closed by the client or server.

FastAPI provides WebSocketDisconnect to handle disconnection events.

For example:
- A user closes their browser.
- A user leaves a chat room.
- A network connection is interrupted.
- A client manually disconnects.
"""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()


@app.websocket("/ws")
async def websocket_disconnect(websocket: WebSocket):

    await websocket.accept()

    print("Client connected")

    try:

        while True:

            message = await websocket.receive_text()

            print(f"Received: {message}")

            await websocket.send_text(
                f"Server response: {message}"
            )

    except WebSocketDisconnect:

        print("Client disconnected successfully")