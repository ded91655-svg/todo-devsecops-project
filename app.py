from flask import Flask, request, jsonify
import redis

app = Flask(__name__)
r = redis.Redis(host='db', port=6379, decode_responses=True)

@app.route('/tasks', methods=['GET', 'POST'])
def tasks():
    if request.method == 'POST':
        task = request.json.get('task')
        r.lpush('todo_list', task)
        return jsonify({"status": "added", "task": task}), 201
    tasks = r.lrange('todo_list', 0, -1)
    return jsonify({"tasks": tasks})

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "version": "2.0"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

