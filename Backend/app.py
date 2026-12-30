from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

submissions = []


@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "Flask backend running"}), 200


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or request.form.to_dict()
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()

    if not name or not email:
        return jsonify({"error": "Both name and email are required."}), 400

    entry = {"id": len(submissions) + 1, "name": name, "email": email}
    submissions.append(entry)
    return jsonify({"message": "Data submitted successfully", "data": entry}), 201


@app.route("/submissions", methods=["GET"])
def list_submissions():
    return jsonify(submissions), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
