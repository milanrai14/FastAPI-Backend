"""
Connection Manager is a class responsible for managing multiple active WebSocket
connections. 

It keeps track of connected clients and provides methods to connect, disconnect, and 
send messages to individual clients.

For example, in a chat application, a connection manager can maintain a list of all
currently connected users.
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

    async def send_personal_message(
        self,
        message: str,
        websocket: WebSocket
    ):

        await websocket.send_text(message)


manager = ConnectionManager()


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await manager.connect(websocket)

    try:

        while True:

            message = await websocket.receive_text()

            await manager.send_personal_message(
                f"Your message: {message}",
                websocket
            )

    except WebSocketDisconnect:

        manager.disconnect(websocket)

        print("Client disconnected")