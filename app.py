from flask import Flask, request, jsonify
import requests, threading
from datetime import datetime

app = Flask(__name__)

MANYCHAT_WEBHOOK = "https://wh.manychat.com/tgwh/tg0o83f4yg73hfgi73f2g89938g/7135960777/18b23888f78b95bca8b6c0250494e999d8ab694e"
MONITOR_WEBHOOK  = "https://webhook.site/07da2d7a-d596-4047-bca0-e5a188fbb094"

def forward(url, payload):
    try:
        requests.post(url, json=payload, timeout=5)
    except Exception as e:
        print(f"Erro ao enviar para {url}: {e}")

@app.route("/", methods=["GET"])
def home():
    return "Servidor Flask rodando na Railway ✅", 200

@app.route("/telegram", methods=["GET"])
def telegram_health():
    return "Rota do Telegram ativa ✅", 200

@app.route("/telegram", methods=["POST"])
def telegram():
    data = request.get_json(silent=True) or {}
    print("[TG]", datetime.now().isoformat(), data)

    threading.Thread(target=forward, args=(MANYCHAT_WEBHOOK, data)).start()
    threading.Thread(target=forward, args=(MONITOR_WEBHOOK,  data)).start()

    return jsonify({"ok": True}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
