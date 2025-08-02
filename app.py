from flask import Flask, render_template, request, Response
import subprocess
import os
from functools import wraps

app = Flask(__name__)

# Basic authentication credentials
USERNAME = "admin"
PASSWORD = "admin"  # Change this to a strong password

# Basic auth decorator
def check_auth(username, password):
    return username == USERNAME and password == PASSWORD

def authenticate():
    return Response(
        'Login required', 401,
        {'WWW-Authenticate': 'Basic realm="Login Required"'})

def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return authenticate()
        return f(*args, **kwargs)
    return decorated

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/reboot', methods=['POST'])
@requires_auth
def reboot():
    try:
        subprocess.run(['sudo', 'reboot'], check=True)
        return 'Reboot command executed', 200
    except subprocess.CalledProcessError:
        return 'Error executing reboot command', 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
