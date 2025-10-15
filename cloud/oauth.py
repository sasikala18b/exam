from flask import Flask, session, redirect
from authlib.integrations.flask_client import OAuth

app = Flask(__name__)
app.secret_key = "qelmfeognmgeogn"

oauth = OAuth(app)
cid = "C9Rz1jiKxF5gN4GaUGns1pTtYMtXfeiL"
csec = "mi1P5qmeZt48w8ltgD9fzW60axbf8LE8R1Ir2UnmrIpLCVtWPqr034OriJqd6GuU"
cdom = "dev-trop1eairbtowoyp.us.auth0.com"
cb = "http://localhost:5050/callback"

auth0 = oauth.register(
    "auth0",
    client_id=cid,
    client_secret=csec,
    client_kwargs={"scope": "openid profile email"},
    server_metadata_url=f"https://{cdom}/.well-known/openid-configuration"
)

@app.route("/")
def home():
    user = session.get("u")
    if user:
        return f"<h1> Welcome {user['name']} <a href='/out'>Logout</a></h1>"
    return "<h1>Welcome Guest <a href='/in'>Login</a></h1>"

@app.route("/in")
def login():
    return oauth.auth0.authorize_redirect(redirect_uri=cb)

@app.route("/callback")
def callback():
    token = auth0.authorize_access_token()
    session["u"] = token["userinfo"]
    return redirect("/")

@app.route("/out")
def out():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=5050)
