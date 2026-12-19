"""
Basic WebSocket establishes a persistent connection between a client and a server. Once
the connection is accepted, both sides can communicate without creating a new HTTP request for every messages.
"""
from fastapi import FastAPI, WebSocket

app = FastAPI(title="Basic WebSocket")

@app.websocket("/ws")
async def basic_websocket(websocket: WebSocket):
    await websocket.accept()

    await websocket.send_text("WebSocket connection established!")

    message = await websocket.receive_text()

    await websocket.send_text(f"Server received: {message}")