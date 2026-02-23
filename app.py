from flask import Flask, request, render_template_string

app = Flask(__name__)

# Insecure: plaintext password storage
users = {
    "admin": "admin123"
}

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users and users[username] == password:
            message = "Login Successful!"
        else:
            message = "Invalid Credentials"

    return render_template_string('''
        <h2>Login Page (Insecure Version)</h2>
        <form method="POST">
            Username: <input name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
        <p>{{ message }}</p>
    ''', message=message)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)