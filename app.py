from flask import Flask, jsonify, request

app = Flask(__name__)

class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

def find_event(id):
    return next((e for e in events if e.id == id), None)

@app.route("/")
def index():
    return jsonify({"message": "Welcome to the Events API"})

@app.route("/events", methods=["GET"])
def get_events():
    return jsonify([e.to_dict() for e in events])

@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    new_id = max((e.id for e in events), default=0) + 1
    new_event = Event(new_id, data["title"])
    events.append(new_event)

    return jsonify(new_event.to_dict()), 201

@app.route("/events/<int:id>", methods=["PATCH"])
def update_event(id):
    event = find_event(id)

    if not event:
        return jsonify({"error": "Event not found"}), 404

    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    event.title = data["title"]
    return jsonify(event.to_dict()), 200

@app.route("/events/<int:id>", methods=["DELETE"])
def delete_event(id):
    event = find_event(id)

    if not event:
        return jsonify({"error": "Event not found"}), 404

    events.remove(event)
    return jsonify({"message": f"Event {id} deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)