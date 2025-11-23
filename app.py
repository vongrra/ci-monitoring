import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    # Check if request wants HTML or JSON
    if request.headers.get('Accept') and 'application/json' in request.headers.get('Accept'):
        return jsonify({"message": "Hello from Python on SAP BTP!"})
    return render_template('index.html')

@app.route("/api")
def api_home():
    return jsonify({"message": "Hello from Python on SAP BTP!"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "my-python-service"})

@app.route("/bigjson")
def big_json():
    data = {"records": [{"id": i, "text": "x" * 1000} for i in range(10000)]}
    return jsonify(data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    print(f"Starting app on port {port}")
    app.run(host="0.0.0.0", port=port, debug=False)