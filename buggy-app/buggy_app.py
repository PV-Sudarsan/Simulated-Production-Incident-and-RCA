from flask import Flask, jsonify
import logging
import os
import random
import time

app = Flask(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

FAIL_RATE = float(os.getenv("FAIL_RATE", "0.25"))

@app.get("/")
def home():
    return jsonify({"message": "Buggy app is running", "fail_rate": FAIL_RATE})

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.get("/process")
def process():
    request_id = random.randint(1000, 9999)
    logging.info("request_id=%s started /process", request_id)
    time.sleep(random.uniform(0.05, 0.2))

    if random.random() < FAIL_RATE:
        logging.error("request_id=%s simulated downstream timeout", request_id)
        return jsonify({"status": "error", "error": "simulated downstream timeout"}), 500

    logging.info("request_id=%s completed /process", request_id)
    return jsonify({"status": "ok", "request_id": request_id})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
