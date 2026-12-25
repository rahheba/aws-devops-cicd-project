
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Cloud & DevOps Project</h1>
    <h2>Automated CI/CD Pipeline</h2>
    <p>Application Version: 3.0</p>
    <p>Deployment Status: Successful</p>
    <h3>Automatic Deployment Verified!</h3>
    <p>Deployed using GitHub Actions, Docker and AWS.</p>
    """

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
