from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Whanos Test!"

@app.route('/health')
def health():
    return {"status": "ok", "service": "whanos-test"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)