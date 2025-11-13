# Django Async Events Demos

Two complete demos showing real-time user activity tracking (login/logout events) using different async technologies.

![Websockets Demo](websocket_demo.png)
![Server-Side-Events Demo](sse_demo.png)

## Features

- **Real-time Updates**: See who logged in/out in the last 15 minutes
- **Two Technologies**: WebSocket (Django Channels) and SSE (django-eventstream)
- **Two Frontend Approaches**: Vanilla JavaScript and HTMX for each demo
- **Simple Authentication**: Auto-register on first login
- **Minimal Styling**: Clean, focused UI

## Tech Stack

### WebSocket Demo
- Django Channels
- Daphne ASGI Server
- WebSocket Protocol
- In-memory channel layer

### SSE Demo
- django-eventstream
- Daphne ASGI Server
- Server-Sent Events (SSE)
- Standard HTTP streaming

## Installation

1. **Activate virtual environment** (already exists):
```bash
source .venv/bin/activate
```

2. **Dependencies are already installed**:
- Django 5.2.8
- channels
- daphne
- django-eventstream

3. **Database is already migrated**

## Running the Demos

### Create Test Users (Optional)

Create 10 test users (user1-user10) with password `pass123`:

```bash
source .venv/bin/activate
python manage.py create_test_users
```

### Start the Server

Start the Daphne server:

```bash
source .venv/bin/activate
daphne -b 0.0.0.0 -p 8000 django_async_events.asgi:application
```

Then open your browser to:
- **Home**: http://localhost:8000/
- **WebSocket Demo**: http://localhost:8000/websocket/login/
- **SSE Demo**: http://localhost:8000/sse/login/

### Test Credentials

You can login with:
- **Username**: user1, user2, user3, ... user10 (or any new username)
- **Password**: pass123 (or any password for new users - auto-registers)

## How to Test

1. Open the demo in **multiple browser windows or tabs**
2. Login with different usernames in each window (any password works - auto-registers)
3. Watch the user list update in **real-time** across all windows
4. Try logging out and see the updates propagate instantly
5. Compare **Vanilla JS** vs **HTMX** implementations

## Project Structure

```
django_async_events/
├── accounts/                # User management
│   └── management/
│       └── commands/
│           └── create_test_users.py  # Creates test users
├── websocket_demo/          # WebSocket implementation
│   ├── consumers.py         # WebSocket consumer
│   ├── routing.py           # WebSocket URL routing
│   ├── views.py             # Login/logout views
│   ├── models.py            # UserActivity model
│   └── urls.py              # HTTP URL patterns
├── sse_demo/                # SSE implementation
│   ├── views.py             # SSE views and event broadcasting
│   ├── urls.py              # HTTP URL patterns (includes eventstream)
│   └── models.py            # (uses websocket_demo.models)
├── templates/
│   ├── home.html            # Landing page
│   ├── websocket_demo/      # WebSocket templates
│   │   ├── login.html
│   │   ├── vanilla.html     # Vanilla JS version
│   │   └── htmx.html        # HTMX version
│   └── sse_demo/            # SSE templates
│       ├── login.html
│       ├── vanilla.html     # Vanilla JS version
│       └── htmx.html        # HTMX version
└── django_async_events/
    ├── settings.py          # Django settings
    ├── urls.py              # Main URL configuration
    └── asgi.py              # ASGI configuration with Channels routing
```

## Key Differences

### WebSocket vs SSE

**WebSocket:**
- ✅ Bidirectional communication
- ✅ Lower latency
- ✅ Better for interactive apps
- ❌ More complex setup
- ❌ Requires special protocol

**SSE:**
- ✅ Simpler implementation
- ✅ Works over standard HTTP
- ✅ Auto-reconnection built-in
- ✅ Better for server-to-client updates
- ❌ Unidirectional only (server → client)

### Vanilla JS vs HTMX

**Vanilla JS:**
- Full control over WebSocket/SSE connection
- Manual DOM manipulation
- More code but more flexible

**HTMX:**
- Declarative attributes in HTML
- Less JavaScript code
- Automatic handling with extensions (ws.js, sse.js)

## Implementation Details

### WebSocket Flow
1. Client connects to `ws://localhost:8000/ws/user-activity/`
2. Consumer sends initial user list on connection
3. On login/logout, view broadcasts to all connected clients via channel layer
4. All clients receive updates instantly

### SSE Flow
1. Client connects to `/sse/events/` endpoint
2. Client fetches initial data via `/sse/api/users/`
3. On login/logout, view sends SSE event to all listeners
4. All clients receive updates via event stream

### User Activity Tracking
- `UserActivity` model stores login/logout events with timestamps
- `get_recent_users()` method filters last 15 minutes
- Only shows users whose last action was "login"
- Automatically excludes logged-out users

## Notes

- Uses in-memory channel layer (not for production)
- Auto-registers users on first login (demo purposes)
- No password validation (demo purposes)
- CSRF protection enabled for forms
- Both demos share the same UserActivity model

