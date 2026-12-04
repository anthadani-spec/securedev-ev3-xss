from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    user_input = escape(request.args.get('input', ''))
    return f"""
    <html>
        <head><title>App Segura - EV3 DevSecOps</title></head>
        <body style="font-family: Arial, sans-serif; margin: 40px;">
            <h2>Entrada procesada de forma segura:</h2>
            <p>{user_input}</p>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
