from flask import Flask, render_template, request, jsonify
from datetime import datetime
import uuid

app = Flask(__name__)

# In-memory storage for messages and users
messages = []
users = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/join', methods=['POST'])
def join():
    data = request.get_json()
    username = data.get('username', '').strip()
    
    if not username:
        return jsonify({'error': 'Username is required'}), 400
    
    if len(username) > 20:
        return jsonify({'error': 'Username too long (max 20 chars)'}), 400
    
    # Check if username is taken
    if any(u['name'] == username for u in users.values()):
        return jsonify({'error': 'Username already taken'}), 409
    
    user_id = str(uuid.uuid4())
    color = data.get('color', '#4f8ef7')
    users[user_id] = {
        'id': user_id,
        'name': username,
        'color': color,
        'joined_at': datetime.now().isoformat()
    }
    
    # System join message
    messages.append({
        'id': str(uuid.uuid4()),
        'type': 'system',
        'text': f'{username} joined the chat',
        'timestamp': datetime.now().isoformat()
    })
    
    return jsonify({'user_id': user_id, 'username': username, 'color': color})

@app.route('/api/leave', methods=['POST'])
def leave():
    data = request.get_json()
    user_id = data.get('user_id')
    
    if user_id in users:
        username = users[user_id]['name']
        del users[user_id]
        messages.append({
            'id': str(uuid.uuid4()),
            'type': 'system',
            'text': f'{username} left the chat',
            'timestamp': datetime.now().isoformat()
        })
    
    return jsonify({'ok': True})

@app.route('/api/messages', methods=['GET'])
def get_messages():
    since = request.args.get('since', None)
    
    if since:
        filtered = [m for m in messages if m['timestamp'] > since]
    else:
        filtered = messages[-50:]  # Last 50 messages on initial load
    
    return jsonify({
        'messages': filtered,
        'users': list(users.values()),
        'user_count': len(users)
    })

@app.route('/api/send', methods=['POST'])
def send_message():
    data = request.get_json()
    user_id = data.get('user_id')
    text = data.get('text', '').strip()
    
    if not text:
        return jsonify({'error': 'Message cannot be empty'}), 400
    
    if len(text) > 500:
        return jsonify({'error': 'Message too long (max 500 chars)'}), 400
    
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    
    user = users[user_id]
    msg = {
        'id': str(uuid.uuid4()),
        'type': 'message',
        'user_id': user_id,
        'username': user['name'],
        'color': user['color'],
        'text': text,
        'timestamp': datetime.now().isoformat()
    }
    messages.append(msg)
    
    # Keep messages from growing too large
    if len(messages) > 500:
        messages.pop(0)
    
    return jsonify({'ok': True, 'message': msg})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
