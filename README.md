# ChatBox — Python Flask Chat App

A real-time chat website built with Python (Flask) and vanilla JS.

## Features
- Multi-user real-time chat (via polling)
- Custom username + color picker
- Online users sidebar
- System join/leave messages
- Message history (last 50 loaded on join)
- Responsive, keyboard-friendly UI

## Project Structure
```
chat_app/
├── app.py              ← Flask backend (API routes)
├── requirements.txt    ← Dependencies
└── templates/
    └── index.html      ← Frontend (HTML + CSS + JS)
```

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the server
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```
Open in multiple tabs/browsers to chat between users!

## API Endpoints
| Method | Route | Description |
|--------|-------|-------------|
| POST | `/api/join` | Join the chat room |
| POST | `/api/leave` | Leave the chat room |
| GET | `/api/messages` | Fetch messages (supports `?since=` for polling) |
| POST | `/api/send` | Send a message |

## Notes
- Messages are stored in-memory (cleared on server restart)
- Supports up to ~500 messages in history
- Uses 1.5s polling (no WebSocket needed for basic use)
- For production: add a database and use Flask-SocketIO for true real-time
