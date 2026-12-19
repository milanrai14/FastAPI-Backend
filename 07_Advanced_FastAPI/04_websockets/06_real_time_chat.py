"""
Real-Time Chat is an application that allows multiple users to exchange messages instantly through a persistent WebSocket connection without refreshing the page.

A real-time chat application uses:
- WebSocket connections.
- Connection Manager.
- Message receiving.
- Message broadcasting.
- Disconnection handling.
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

        disconnected = []

        for connection in self.active_connections:

            try:
                await connection.send_text(message)

            except Exception:
                disconnected.append(connection)

        for connection in disconnected:
            self.disconnect(connection)


manager = ConnectionManager()


@app.websocket("/ws/chat/{username}")
async def real_time_chat(
    websocket: WebSocket,
    username: str
):

    await manager.connect(websocket)

    await manager.broadcast(
        f"{username} joined the chat!"
    )

    try:

        while True:

            message = await websocket.receive_text()

            chat_message = f"{username}: {message}"

            await manager.broadcast(chat_message)

    except WebSocketDisconnect:

        manager.disconnect(websocket)

        await manager.broadcast(
            f"{username} left the chat!"
        )