# AI Text-to-Speech Processor

A minimal brokerless asynchronous text-to-speech processing system for Flask, perfect for single-user local development.

## Features

- **No external dependencies** - No Redis, RabbitMQ, or Celery needed
- **Thread-based background processing** - Uses Python's built-in threading
- **In-memory state management** - Simple dictionary storage
- **Polling-based status updates** - JavaScript polls for task completion
- **Text-to-speech simulation** - Convert text to dummy audio files
- **Simulate route for testing** - Built-in AI delay simulation

## Installation

### 1. Create a Virtual Environment

```bash
# Create virtual environment
python -m venv env

# Activate on Linux/macOS
source env/bin/activate

# Activate on Windows
env\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Flask App

```bash
python app.py
```

The server will start at `http://localhost:5000`

## Quick Start

### 1. Open the UI

Navigate to `http://localhost:5000` in your browser

### 3. Submit a text-to-speech task

- Enter text in the textarea (required)
- Optionally adjust processing delay (1-60 seconds)
- Click "Convert to Speech"
- Watch the status update in real-time
- Get a dummy audio filename when complete

## API Endpoints

### `POST /process`

Submit a new text-to-speech task for background processing.

**Request:**
```json
{
  "text": "Hello, this is a test for text to speech conversion",  // Required
  "delay": 10  // Optional, default 10 seconds
}
```

**Response:**
```json
{
  "task_id": "a1b2c3d4",
  "status": "accepted",
  "message": "TTS task queued with 10s delay"
}
```

### `GET /status/<task_id>`

Check the status of a task.

**Response (processing):**
```json
{
  "status": "processing",
  "result": null,
  "timestamp": "2026-01-11T11:00:00"
}
```

**Response (completed):**
```json
{
  "status": "completed",
  "result": "Text-to-speech processing complete! Generated audio file: tts_output_a1b2c3d4.mp3",
  "filename": "tts_output_a1b2c3d4.mp3",
  "text_length": 55,
  "timestamp": "2026-01-11T11:00:10"
}
```

### `POST /simulate`

**Synchronous** simulation endpoint (for comparison/testing).

**Request:**
```json
{
  "delay": 5  // Optional, default 5 seconds
}
```

**Response:**
```json
{
  "message": "Simulation complete after 5 seconds",
  "mode": "synchronous"
}
```

## Architecture

```
┌─────────────────┐
│   Browser (JS)  │
│  (Polls every   │
│    1 second)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Flask Server  │
│  - /process     │
│  - /status/*    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Thread Executor │
│  (Worker Thread)│
└─────────────────┘
```

## How It Works

1. User submits text via `/process` with text and optional delay
2. Server generates a UUID4 task ID (shortened to 8 chars)
3. Task state stored in `tasks_db` dictionary
4. Background thread started with `simulate_ai_task()`
5. Server returns immediately with 202 Accepted
6. JavaScript polls `/status/<task_id>` every second
7. Worker thread simulates TTS processing and generates dummy filename
8. Next poll returns completed status, result, and generated filename

## Suitable For

✅ Single-user local applications  
✅ Prototypes and MVPs  
✅ Text-to-speech simulation demos  
✅ AI processing demos  
✅ Long-running Python scripts  
✅ Tasks that fit in memory  

## Not Suitable For

❌ Multi-user production environments  
❌ Tasks requiring persistence across restarts  
❌ High-throughput processing  
❌ Distributed computing  
❌ Critical background jobs  

## Extending This

If you need more features later:

1. **Task persistence**: Add SQLite or JSON file storage
2. **Better UX**: Use Server-Sent Events instead of polling
3. **Progress updates**: Modify `simulate_ai_task()` to report progress
4. **Task cancellation**: Add threading.Event for graceful shutdown
5. **Scaling**: Migrate to Celery + Redis when you outgrow this

## License

MIT - Use as you like!
