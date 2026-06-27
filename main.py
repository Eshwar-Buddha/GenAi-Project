from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from dotenv import load_dotenv
import re
import webbrowser
import threading

from prompts import SYSTEM_PROMPT
from memory import MeetingMemory

# ---------------- SETUP ----------------
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

app = Flask(__name__)

# Initialize memory
memory = MeetingMemory()
latest_output = ""


# ---------------- LANDING PAGE ----------------
@app.route('/')
def home():
    return render_template('index.html')


# ---------------- INPUT PAGE ----------------
@app.route('/input')
def input_page():
    return render_template('input.html')


# ---------------- OUTPUT PAGE ----------------
@app.route('/output')
def output_page():
    return render_template('output.html', result=latest_output)


# ---------------- GENERATE RESPONSE ----------------
@app.route('/generate', methods=['POST'])
def generate():
    global latest_output

    data = request.get_json()
    notes = data.get("notes", "")

    if not notes.strip():
        return jsonify({"result": "Please provide input"}), 400

    try:
        model = genai.GenerativeModel('gemini-2.5-flash')

        context = memory.get_context()

        full_query = f"""{SYSTEM_PROMPT}

Context:
{context}

Notes:
{notes}
"""

        response = model.generate_content(full_query)

        raw_output = getattr(response, "text", "No response generated.")

        # ---------------- CLEAN OUTPUT ----------------
        clean_output = raw_output
        clean_output = re.sub(r'[#*`]', '', clean_output)
        clean_output = re.sub(r'([a-zA-Z]):([A-Z])', r'\1: \2', clean_output)
        clean_output = re.sub(r'([a-z])([A-Z])', r'\1 \2', clean_output)
        clean_output = re.sub(r'\n\s*\n', '\n\n', clean_output)

        result = clean_output.strip()

        # ---------------- FIXED SIGNATURE ----------------
        result += "\n\n---\nActionForge AI - Group 16"

        # ---------------- MEMORY STORE ----------------
        memory.add(result[:200])
        latest_output = result

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"result": f"Error: {str(e)}"}), 500


# ---------------- MEMORY API ----------------
@app.route('/memory', methods=['GET'])
def get_memory():
    try:
        return jsonify({"memory": memory.history})
    except Exception as e:
        return jsonify({"memory": [], "error": str(e)})


# ---------------- AUTO OPEN BROWSER ----------------
def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")


# ---------------- RUN APP ----------------
if __name__ == "__main__":

    # Prevent duplicate browser opening (Flask reloader safe)
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        threading.Timer(1.0, open_browser).start()

    app.run(debug=True, port=5000)
