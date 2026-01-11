import uuid
import time
from threading import Thread
from flask import Flask, jsonify, request, render_template
from datetime import datetime

app = Flask(__name__)

# In-memory task storage
tasks_db = {}


def simulate_ai_task(task_id, text, delay_seconds=10):
    """Simulate a text-to-speech AI processing task with sleep"""
    try:
        # Update: processing (already set, but could add progress here)
        for i in range(delay_seconds):
            time.sleep(1)
            # Optional: could update progress here if needed
            
        # Simulate successful TTS result with dummy filename
        dummy_filename = f"tts_output_{task_id}.mp3"
        tasks_db[task_id] = {
            "status": "completed",
            "result": f"Text-to-speech processing complete! Generated audio file: {dummy_filename}",
            "filename": dummy_filename,
            "text_length": len(text),
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        tasks_db[task_id] = {
            "status": "error",
            "result": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


@app.route('/')
def index():
    """Serve the main UI"""
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process():
    """Accept a new task and start processing"""
    data = request.get_json() or {}
    text = data.get('text', '')  # Get text input
    delay = data.get('delay', 10)  # Default 10 second delay
    
    # Validate text input
    if not text or not text.strip():
        return jsonify({
            "status": "error",
            "message": "Text input is required"
        }), 400
    
    # Generate task ID (short version for easier reading)
    task_id = str(uuid.uuid4())[:8]
    
    # Initialize task state
    tasks_db[task_id] = {
        "status": "processing",
        "result": None,
        "timestamp": datetime.utcnow().isoformat()
    }
    
    # Start background thread
    thread = Thread(target=simulate_ai_task, args=(task_id, text, delay))
    thread.daemon = True
    thread.start()
    
    return jsonify({
        "task_id": task_id,
        "status": "accepted",
        "message": f"TTS task queued with {delay}s delay"
    }), 202


@app.route('/status/<task_id>')
def get_status(task_id):
    """Get the current status of a task"""
    task = tasks_db.get(task_id)
    if not task:
        return jsonify({
            "status": "not_found",
            "message": "Task does not exist"
        }), 404
    
    return jsonify(task)


@app.route('/simulate', methods=['POST'])
def simulate():
    """Direct simulation endpoint (optional, for testing)"""
    data = request.get_json() or {}
    delay = data.get('delay', 5)
    
    # Just sleep and return immediately (synchronous, for comparison)
    time.sleep(delay)
    return jsonify({
        "message": f"Simulation complete after {delay} seconds",
        "mode": "synchronous"
    })


if __name__ == '__main__':
    app.run(debug=True, threaded=True)
