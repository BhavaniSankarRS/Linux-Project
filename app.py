from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__)

# Serve the homepage
@app.route('/')
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

# Serve the CSS file manually
@app.route('/style.css')
def css():
    return send_from_directory(os.getcwd(), 'style.css')

# API endpoint for analysis
@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    text = data.get("text", "")
    score = len(text) % 10
    eco_tips = [
        "Use energy-efficient appliances 🌞",
        "Switch to reusable water bottles 💧",
        "Plant a tree this weekend 🌱",
        "Turn off lights when not in use 💡",
        "Use public transport more often 🚲",
    ]
    tip = eco_tips[score % len(eco_tips)]
    return jsonify({
        "result": f"Eco score for your text is {score}/10 🌿",
        "tip": tip
    })

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
