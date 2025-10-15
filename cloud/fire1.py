from flask import Flask, request, render_template_string, session, redirect
import requests

app = Flask(__name__)
app.secret_key = '764f92e961f181e89f5cce90d712bf3eeadaa7cc'

API_KEY = 'AIzaSyCiTMg4DdfgK4RkqNhW5jnqfp6mTOFYkA8'

page_template = '''
<h2>{{ title }}</h2>
<form method="post">
  Email:<br><input type="email" name="email" required><br>
  Password:<br><input type="password" name="password" required><br><br>
  <input type="submit" value="{{ btn_text }}">
</form>
{% if message %}
<p>{{ message }}</p>
{% endif %}
<a href="{{ alt_link }}">{{ alt_text }}</a>
'''

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    message = ''
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        payload = {"email": email, "password": password, "returnSecureToken": True}
        url = f'https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={API_KEY}'
        res = requests.post(url, json=payload)
        data = res.json()
        if 'idToken' in data:
            message = 'Signup successful! You can now <a href="/login">login</a>.'
        else:
            message = data.get('error', {}).get('message', 'Signup failed')
    return render_template_string(page_template, title='Create Account', btn_text='Sign Up', message=message, alt_link='/login', alt_text='Already have an account? Login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        payload = {"email": email, "password": password, "returnSecureToken": True}
        url = f'https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}'
        res = requests.post(url, json=payload)
        data = res.json()
        if 'idToken' in data:
            session['user'] = email
            return f'Logged in as {email} <br><a href="/logout">Logout</a>'
        else:
            message = data.get('error', {}).get('message', 'Login failed')
    return render_template_string(page_template, title='Login', btn_text='Login', message=message, alt_link='/signup', alt_text='Create an account')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/')
def index():
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)