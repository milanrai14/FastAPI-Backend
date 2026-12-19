"""
Broadcast Messaging is the process of sending the same message from the server to a;;
currently connected WebSocket clients simultaneously.
For example, in a group chat, when one user sends a messsages, all connected users
receive that messages.
"""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()


class ConnectionManager:

    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):

        await websocket.accept()

        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):

        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str):

        for connection in self.active_connections:

            await connection.send_text(message)


manager = ConnectionManager()


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await manager.connect(websocket)

    try:

        while True:

            message = await websocket.receive_text()

            await manager.broadcast(
                f"New message: {message}"
            )

    except WebSocketDisconnect:

        manager.disconnect(websocket)

        print("Client disconnected")