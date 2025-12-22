from flask import Flask, render_template, request, jsonify
from database import init_db, get_db
from llm import LocalLLM

app = Flask(__name__)
llm = LocalLLM()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/debug", methods=["POST"])
def debug():
    data = request.json
    code = data["code"]
    language = data["language"]

    result = llm.analyze(code, language)

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO debug_logs (language, code, error, fix, explanation)
        VALUES (?, ?, ?, ?, ?)
    """, (
        language,
        code,
        result["error"],
        result["fix"],
        result["explanation"]
    ))

    conn.commit()
    conn.close()

    return jsonify(result)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
