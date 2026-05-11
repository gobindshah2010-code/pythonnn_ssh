from flask import Blueprint, request, redirect, session

login_bp = Blueprint("login", __name__)

@login_bp.route("/", methods=["GET", "POST"])
def login():
    error = ""   # 🔥 store error message

    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "1234":
            session["user"] = "admin"
            return redirect("/dashboard")
        else:
            error = "❌ Invalid username or password"

    return f'''
        <h2>Login</h2>

        <p style="color:red;">{error}</p>

        <form method="POST">
            Username: <input name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit">
        </form>
    '''