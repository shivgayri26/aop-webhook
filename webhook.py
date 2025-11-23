# webhook.py
from flask import Flask, request, jsonify
import os, time, json

app = Flask(__name__)

SECRET = os.environ.get('KITE_POSTBACK_SECRET', '')

@app.route('/kite/callback', methods=['GET','POST'])
def kite_callback():
    if request.method == 'GET':
        return jsonify({"status":"ok","message":"Kite callback active"}), 200
    try:
        payload = request.get_json(force=True)
    except Exception:
        payload = {"raw": request.get_data(as_text=True)}
    # naive local log
    with open('kite_postbacks.log','a', encoding='utf-8') as f:
        f.write(json.dumps({"ts": time.time(), "body": payload}) + "\n")
    return jsonify({"received": True}), 200

if __name__ == '__main__':
    # direct run for local test (works on Windows)
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)
