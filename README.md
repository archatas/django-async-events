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
- **WebSocket Demo**: http://localhost:8000/accounts/login/?demo=websocket
- **SSE Demo**: http://localhost:8000/accounts/login/?demo=sse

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
├── accounts/                # Unified authentication & user management
│   ├── management/
│   │   └── commands/
│   │       └── create_test_users.py  # Creates test users
│   ├── models.py            # UserActivity model
│   ├── views.py             # Login/logout views & API
│   ├── signals.py           # Signal handlers for login/logout events
│   ├── urls.py              # Authentication URL patterns
│   └── apps.py              # App config with signal registration
├── websocket_demo/          # WebSocket implementation
│   ├── consumers.py         # WebSocket consumer
│   ├── routing.py           # WebSocket URL routing
│   ├── views.py             # Demo views (vanilla & htmx)
│   └── urls.py              # HTTP URL patterns
├── sse_demo/                # SSE implementation
│   ├── views.py             # Demo views (vanilla & htmx)
│   └── urls.py              # HTTP URL patterns (includes eventstream)
├── templates/
│   ├── home.html            # Landing page
│   ├── accounts/
│   │   └── login.html       # Unified login page
│   ├── websocket_demo/      # WebSocket templates
│   │   ├── vanilla.html     # Vanilla JS version
│   │   └── htmx.html        # HTMX version
│   └── sse_demo/            # SSE templates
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

### Real-World Use Cases

**When to Use WebSockets:**

1. **Chat Applications** (Slack, Discord, WhatsApp Web) - Bidirectional messaging with typing indicators and instant delivery
2. **Collaborative Editing** (Google Docs, Figma, Notion) - Multiple users editing simultaneously with real-time cursor positions
3. **Online Gaming** (Multiplayer games, Chess.com) - Player moves and game state synchronization requiring low latency
4. **Trading Platforms** (Robinhood, Coinbase, Interactive Brokers) - Real-time price updates with bidirectional order placement
5. **Video Conferencing** (Zoom, Google Meet) - WebRTC signaling and real-time control messages for mute/screen share

**When to Use SSE:**

1. **News Feeds & Social Media** (Twitter/X timeline, Facebook feed) - Server pushes new posts without needing client responses
2. **Live Sports Scores** (ESPN, TheScore) - Unidirectional score updates broadcast to all viewers with auto-reconnection
3. **Stock Tickers & Dashboards** (Bloomberg Terminal, Analytics dashboards) - Continuous market data stream over standard HTTP
4. **Notification Systems** (GitHub notifications, Email alerts) - Server pushes notifications when events occur
5. **Server Monitoring & Logs** (Datadog, Grafana, Log viewers) - Real-time streaming of metrics and log entries to clients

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
3. On login/logout, Django signals trigger broadcast to all connected clients via channel layer
4. All clients receive updates instantly

### SSE Flow
1. Client connects to `/sse/events/` endpoint
2. Client fetches initial data via `/accounts/api/users/`
3. On login/logout, Django signals send SSE event to all listeners
4. All clients receive updates via event stream

### User Activity Tracking
- `UserActivity` model (in accounts app) stores login/logout events with timestamps
- `get_recent_users()` method filters last 15 minutes
- Only shows users whose last action was "login"
- Automatically excludes logged-out users

### Signal-Based Architecture
- Django's `user_logged_in` and `user_logged_out` signals trigger all events
- Single signal handler in `accounts/signals.py` broadcasts to both WebSocket and SSE
- Unified authentication in `accounts` app serves both demos
- Clean separation: accounts (auth), websocket_demo (WS), sse_demo (SSE)

## Notes

- Uses in-memory channel layer (not for production)
- Auto-registers users on first login (demo purposes)
- No password validation (demo purposes)
- CSRF protection enabled for forms
- Both demos share the same UserActivity model (in accounts app)
- Unified authentication system with signal-based event broadcasting
- All views protected with `@login_required` decorator

