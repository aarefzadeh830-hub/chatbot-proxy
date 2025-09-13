from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# اینجا می‌تونی مدل رایگان HuggingFace یا سرویس مشابه بذاری
HF_API_URL = "https://api-inference.huggingface.co/models/facebook/blenderbot-400M-distill"
HF_API_KEY = "YOUR_HF_API_KEY"  # کلید رایگان HuggingFace رو جایگزین کن

headers = {"Authorization": f"Bearer {HF_API_KEY}"}

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    response = requests.post(HF_API_URL, headers=headers, json={"inputs": user_message})
    if response.status_code == 200:
        bot_reply = response.json()[0]["generated_text"]
        return jsonify({"reply": bot_reply})
    else:
        return jsonify({"error": response.text}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
