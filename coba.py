from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = [{"id": 1, "title": "Learn GET",
          "done": False}]

def find_task(task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None

# GET /api/tasks   or   /api/tasks?done=true
@app.get("/api/tasks")
def list_tasks():
    done = request.args.get("done")
    if done is None:
        return jsonify(tasks)
    wanted = (done == "true")
    return jsonify([t for t in tasks
                    if t["done"] == wanted])

# POST /api/tasks   body: {"title": "..."}
@app.post("/api/tasks")
def create_task():
    data = request.get_json() or {}
    if "title" not in data:
        return {"error": "title required"}, 400
    task = {"id": len(tasks) + 1,
            "title": data["title"],
            "done": False}
    tasks.append(task)
    return jsonify(task), 201

# PATCH /api/tasks/<id>   body: {"done": true}
@app.patch("/api/tasks/<int:task_id>")
def update_task(task_id):
    task = find_task(task_id)
    if task is None:
        return {"error": "not found"}, 404
    task["done"] = request.json.get("done", True)
    return jsonify(task)

# DELETE /api/tasks/<id>
@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    task = find_task(task_id)
    if task is None:
        return {"error": "not found"}, 404
    tasks.remove(task)
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)

    