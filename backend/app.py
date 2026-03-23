from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from rag_pipeline import process_pdf, ask_question

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "../uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    result = process_pdf(filepath)

    return jsonify({"message": result})


@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    query = data.get("query")

    answer = ask_question(query)

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True, port=5000)