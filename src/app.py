from flask import Flask, request, jsonify
from models import todo  # call model file
from flask_cors import CORS  # to avoid cors error in different frontend like react js or any other

app = Flask(__name__)
CORS(app)

todo = todo.Todo()

# Liveness Probe: Flask uygulaması kilitlendi mi? (Canlılık kontrolü)
@app.route("/healthz", methods=['GET'])
def healthz():
    return jsonify({"status": "healthy"}), 200


# Readiness Probe: Flask uygulaması ve MongoDB bağlantısı hazır mı? (Hazırlık kontrolü)
@app.route("/readiness", methods=['GET'])
def readiness():
    try:
        # Veritabanına test sorgusu atarak bağlantıyı doğruluyoruz
        todo.find({})
        return jsonify({"status": "ready", "database": "connected"}), 200
    except Exception as e:
        # Veritabanı yanıt vermiyorsa 503 dönerek Kubernetes'in trafiği kesmesini sağlıyoruz
        return jsonify({"status": "not_ready", "error": str(e)}), 503


# todo routes
@app.route("/")
def home():
    return {
        "message": "Flask API is running on Kubernetes",
        "endpoints": [
            "/todos/"
        ]
    }
@app.route('/todos/', methods=['GET'])
def get_tasks():
    return jsonify(todo.find({})), 200


@app.route('/todos/<string:todo_id>/', methods=['GET'])
def get_task(todo_id):
    return todo.find_by_id(todo_id), 200


@app.route('/todos/', methods=['POST'])
def add_tasks():
    if request.method == "POST":
        title = request.form['title']
        body = request.form['body']
        response = todo.create({'title': title, 'body': body})
        return response, 201


@app.route('/todos/<string:todo_id>/', methods=['PUT'])
def update_tasks(todo_id):
    if request.method == "PUT":
        title = request.form['title']
        body = request.form['body']
        response = todo.update(todo_id, {'title': title, 'body': body})
        return response, 201


@app.route('/todos/<string:todo_id>/', methods=['DELETE'])
def delete_tasks(todo_id):
    if request.method == "DELETE":
        todo.delete(todo_id)
        return "Record Deleted"


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)