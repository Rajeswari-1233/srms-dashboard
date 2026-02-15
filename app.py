
from flask import Flask, render_template, request, jsonify
from dsa import Student, LinkedList
import os, json

DATA_PATH = os.path.join(os.path.dirname(__file__), "data.json")
app = Flask(__name__)
linked = LinkedList()

def load_data():
    if os.path.exists(DATA_PATH):
        try:
            with open(DATA_PATH, "r", encoding="utf-8") as f:
                arr = json.load(f)
                for it in arr:
                    linked.insert(Student(int(it["roll"]), it["name"], int(it["marks"])))
        except Exception:
            pass

def save_data():
    data = [{"roll": s.roll, "name": s.name, "marks": s.marks} for s in linked.to_list()]
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

load_data()

@app.route("/")
def index():
    total = len(linked.to_list())
    return render_template("index.html", total=total)

@app.route("/students")
def students_page():
    # Always show rank list (merge sort by marks desc)
    linked.sort_by_marks_desc()
    return render_template("students.html")

# ----- API -----
@app.route("/api/students", methods=["GET", "POST"])
def api_students():
    if request.method == "POST":
        data = request.get_json(force=True)
        try:
            roll = int(data.get("roll"))
            name = str(data.get("name")).strip()
            marks = int(data.get("marks"))
        except Exception:
            return jsonify({"ok": False, "error": "Invalid payload"}), 400
        ok = linked.insert(Student(roll, name, marks))
        if not ok:
            return jsonify({"ok": False, "error": "Duplicate roll number"}), 409
        save_data()
        return jsonify({"ok": True})
    else:
        linked.sort_by_marks_desc()
        return jsonify([{"roll": s.roll, "name": s.name, "marks": s.marks} for s in linked.to_list()])

@app.route("/api/search/<int:roll>")
def api_search(roll: int):
    found = linked.binary_search_by_roll(roll)
    if not found:
        return jsonify({"ok": False, "error": "Not found"}), 404
    return jsonify({"ok": True, "student": {"roll": found.roll, "name": found.name, "marks": found.marks}})

if __name__ == "__main__":
    app.run(debug=True)
