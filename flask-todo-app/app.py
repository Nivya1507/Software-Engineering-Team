from flask import Flask, jsonify

app = Flask(__name__)

# Simple To-Do list data
todos = [
    {"id": 1, "task": "Learn Docker", "done": True},
    {"id": 2, "task": "Build Flask App", "done": False},
    {"id": 3, "task": "Push to Docker Hub", "done": False}
]

@app.route('/')
def home():
    return "<h1>Flask To-Do List API</h1><p>Visit /todos to see tasks!</p>"

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

if __name__ == '__main__':
    # Flask must run on 0.0.0.0 to be accessible outside the container
    app.run(host='0.0.0.0', port=5000)