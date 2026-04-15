from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({"message": "API is running"})

@app.route('/health')
def health():
    return jsonify({"message": "healthy"})

@app.route('/me')
def me():
    return jsonify({
        "name": "Adebayo Adewumi Victor",
        "email": "adewumiv3@gmail.com",
        "github": "https://github.com/Adewumicrown"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
