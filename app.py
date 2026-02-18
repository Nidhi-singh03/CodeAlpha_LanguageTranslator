from flask import Flask, render_template, request, jsonify
from googletrans import Translator

app = Flask(__name__)
translator = Translator()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data["text"]
    src = data["source"]
    dest = data["target"]

    translated = translator.translate(text, src=src, dest=dest)

    return jsonify({"translated_text": translated.text})

if __name__ == "__main__":
    app.run(debug=True)
