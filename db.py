from flask import Flask, session, redirect
from login import login_bp
from db2 import main_bp

app = Flask(__name__)
app.secret_key = "secret123"

# 🔥 Dashboard (optional main page)
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    return '''
    <div style="background:#333;padding:10px;">
        <a href="/dashboard" style="color:white;margin-right:15px;">🏠 Dashboard</a>
        <a href="/enter" style="color:white;margin-right:15px;">➕ Add Data</a>
        <a href="/display" style="color:white;margin-right:15px;">📊 View Data</a>
        <a href="/logout" style="color:red;">🚪 Logout</a>
    </div>
    <hr>

    <h1>Dashboard</h1>
    <h3>Welcome!</h3>
    '''

# register routes
app.register_blueprint(login_bp)
app.register_blueprint(main_bp)

app.run(debug=True)