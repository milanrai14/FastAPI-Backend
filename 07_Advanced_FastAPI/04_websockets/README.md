# 04 - WebSocket in FastAPI

## Overview

This module covers WebSocket communication in FastAPI, including establishing persistent connections, sending and receiving messages, handling disconnections, managing multiple clients, broadcasting messages, and building a real-time chat application.

WebSocket enables two-way communication between clients and servers through a single persistent connection without requiring a new HTTP request for every message.

## Learning Objectives

After completing this module, you will understand how to:

- Establish WebSocket connections using FastAPI.
- Send and receive messages between clients and servers.
- Handle WebSocket disconnections.
- Manage multiple active WebSocket connections.
- Broadcast messages to all connected clients.
- Build a basic real-time chat application.
- Understand the difference between HTTP and WebSocket communication.

## Project Structure

```text
04_web_socket/
│
├── 01_basic_websocket.py
├── 02_websocket_receive_and_send.py
├── 03_websocket_disconnect.py
├── 04_connection_manager.py
├── 05_broadcast_messages.py
├── 06_real_time_chat.py
│
├── requirements.txt
└── README.md
```

## Topics Covered

### 01. Basic WebSocket

**Definition:** Basic WebSocket establishes a persistent, two-way communication connection between a client and a server.

Concepts:
- Importing `WebSocket`.
- Defining WebSocket endpoints.
- Accepting WebSocket connections.
- Sending messages using `send_text()`.
- Receiving messages using `receive_text()`.

Endpoint: `ws://127.0.0.1:8000/ws`

### 02. WebSocket Receive and Send

**Definition:** WebSocket receive and send refers to continuously exchanging messages between clients and servers through an established WebSocket connection.

Concepts:
- Sending messages from server to client.
- Receiving messages from client.
- Using `while True` for continuous communication.
- Handling multiple messages through one connection.

Endpoint: `ws://127.0.0.1:8000/ws/chat`

### 03. WebSocket Disconnect

**Definition:** WebSocket disconnection refers to detecting and handling situations where an established WebSocket connection is closed.

Concepts:
- Importing `WebSocketDisconnect`.
- Using `try` and `except`.
- Detecting client disconnections.
- Handling connection closure.
- Graceful disconnection handling.

Endpoint: `ws://127.0.0.1:8000/ws`

### 04. Connection Manager

**Definition:** A Connection Manager is a class responsible for managing multiple active WebSocket connections.

Concepts:
- Creating a `ConnectionManager` class.
- Maintaining active connections.
- Connecting clients.
- Disconnecting clients.
- Sending personal messages.
- Managing multiple WebSocket clients.

Endpoint: `ws://127.0.0.1:8000/ws`

### 05. Broadcast Messages

**Definition:** Broadcasting is the process of sending the same message from the server to all currently connected WebSocket clients.

Concepts:
- Managing active connections.
- Creating a broadcast method.
- Iterating through connected clients.
- Sending messages to multiple clients.
- Handling disconnected connections.

Endpoint: `ws://127.0.0.1:8000/ws`

### 06. Real-Time Chat

**Definition:** A real-time chat application allows multiple users to exchange messages instantly using persistent WebSocket connections.

Concepts:
- Building a multi-user chat system.
- Managing connected users.
- Receiving user messages.
- Attaching usernames to messages.
- Broadcasting messages.
- Handling user joining and leaving notifications.

Endpoint: `ws://127.0.0.1:8000/ws/chat/{username}`

Example:

```text
ws://127.0.0.1:8000/ws/chat/Milan
```

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- WebSockets

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Alternatively, using uv:

```bash
uv add fastapi "uvicorn[standard]" websockets
```

## Running the Applications

Each Python file contains an independent FastAPI application.

Run the required file using Uvicorn.

**01. Basic WebSocket**

```bash
uvicorn 01_basic_websocket:app --reload
```

**02. WebSocket Receive and Send**

```bash
uvicorn 02_websocket_receive_and_send:app --reload
```

**03. WebSocket Disconnect**

```bash
uvicorn 03_websocket_disconnect:app --reload
```

**04. Connection Manager**

```bash
uvicorn 04_connection_manager:app --reload
```

**05. Broadcast Messages**

```bash
uvicorn 05_broadcast_messages:app --reload
```

**06. Real-Time Chat**

```bash
uvicorn 06_real_time_chat:app --reload
```

## Testing WebSocket Connections

Unlike normal REST API endpoints, WebSocket endpoints are not directly tested through the standard Swagger UI request interface.

You can test WebSocket connections using:

- Browser Developer Console.
- Postman WebSocket requests.
- WebSocket testing clients.
- Python WebSocket clients.

Example JavaScript client:

```javascript
const socket = new WebSocket(
    "ws://127.0.0.1:8000/ws"
);

socket.onopen = () => {
    console.log("Connected to server");
    socket.send("Hello FastAPI!");
};

socket.onmessage = (event) => {
    console.log("Server:", event.data);
};

socket.onclose = () => {
    console.log("Connection closed");
};
```

For real-time chat, open multiple browser tabs using different usernames to test message broadcasting.

## Important WebSocket Concepts

| Concept | Description |
|---|---|
| WebSocket | Persistent, two-way communication protocol. |
| `WebSocket` | Provides WebSocket connection functionality. |
| `@app.websocket()` | Defines a WebSocket endpoint. |
| `accept()` | Accepts a WebSocket connection. |
| `receive_text()` | Receives a text message. |
| `send_text()` | Sends a text message. |
| `receive_json()` | Receives JSON data. |
| `send_json()` | Sends JSON data. |
| `WebSocketDisconnect` | Handles WebSocket disconnections. |
| Connection Manager | Manages active WebSocket connections. |
| Broadcast | Sends messages to all connected clients. |
| `ws://` | WebSocket protocol without TLS. |
| `wss://` | Secure WebSocket protocol using TLS. |

## HTTP vs WebSocket

| HTTP | WebSocket |
|---|---|
| Request-response communication. | Two-way communication. |
| Usually uses separate requests. | Uses a persistent connection. |
| Server responds to client requests. | Server can send messages independently. |
| Suitable for REST APIs. | Suitable for real-time applications. |
| Uses HTTP/HTTPS. | Uses WS/WSS. |

## Real-World Applications

WebSocket technology is commonly used in:

1. Real-time messaging applications.
2. Live notifications.
3. Online multiplayer games.
4. Live stock market dashboards.
5. Collaborative applications