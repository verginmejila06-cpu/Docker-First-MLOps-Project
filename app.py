from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My First MLOps Project</title>
        </head>
        <body style="text-align:center; font-family:Arial; margin-top:100px;">
            <h1>Welcome to My MLOps Project!</h1>
            <h2>Docker + Python + Flask</h2>
            <p>My Flask application is running successfully inside Docker.</p>
            <h3>Module 6 - MLOps</h3>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "MLOps Flask App"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)