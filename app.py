import os, requests
from flask import Flask, request, jsonify

app = Flask(__name__)

TOKEN = os.environ.get("WHATSAPP_TOKEN")  # <-- paste your AQ... token in Environment Variables, NOT here
PHONE_ID = "1512147638650044"
VERIFY_TOKEN = "mgn123"

def send(to, text):
    url = f"https://graph.facebook.com/v21.0/{PHONE_ID}/messages"
    headers = {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    data = {"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": text}}
    requests.post(url, headers=headers, json=data)

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "wrong token", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        from_num = msg["from"]
        text = msg["text"]["body"].strip()
        
        if text == "1":
            reply = "MGN INTERLINK Services:\n1. Web Design\n2. Graphic Design\n3. Social Media Management\n4. IT Support\n\nReply with the service name for prices."
        elif text == "2":
            reply = "MGN INTERLINK - We help businesses grow online.\nBased in Harare, Zimbabwe.\nWorking hours: Mon-Sat 8am-6pm"
        elif text == "3":
            reply = "Connecting you to Mzingaye... Please wait, he will reply shortly. Or call +263786189878"
        else:
            reply = "Hello 👋, this is MGN INTERLINK assistant bot, type 1 for services, 2 for information, 3 to talk to Mzingaye."
        send(from_num, reply)
    except:
        pass
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
