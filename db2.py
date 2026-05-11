
from flask import Blueprint, request, redirect, session
import mysql.connector

main_bp = Blueprint("main", __name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="gobind",
        password="bijay@123",
        database="school"
    )

# 📝 ENTER
@main_bp.route("/enter", methods=["GET", "POST"])
def enter():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO school_name (name, address, phone_no) VALUES (%s, %s, %s)",
            (request.form["name"], request.form["address"], request.form["phone"])
        )
        db.commit()
        return redirect("/display")

    return '''
        <h2>Add Data</h2>
        <form method="POST">
            Name: <input name="name"><br><br>
            Address: <input name="address"><br><br>
            Phone: <input name="phone"><br><br>
            <input type="submit">
        </form>

        <br><a href="/dashboard">⬅ Dashboard</a>
    '''


# 📊 DISPLAY
@main_bp.route("/display")
def display():
    if "user" not in session:
        return redirect("/")

    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM school_name")

    output = "<h2>School Data</h2>"
    output += "<table border=1>"
    output += "<tr><th>ID</th><th>Name</th><th>Address</th><th>Phone</th><th>Action</th></tr>"

    for id, name, address, phone in cursor:
        output += f"""
        <tr>
            <td>{id}</td>
            <td>{name}</td>
            <td>{address}</td>
            <td>{phone}</td>
            <td>
                <a href='/edit/{id}'>Edit</a> |
                <a href='/delete/{id}'>Delete</a>
            </td>
        </tr>
        """

    output += "</table>"
    output += '<br><br><a href="/enter">➕ Add More</a>'
    output += '<br><a href="/dashboard">🏠 Dashboard</a>'
    output += '<br><a href="/logout">🚪 Logout</a>'

    return output


# 🔴 DELETE
@main_bp.route("/delete/<int:id>")
def delete(id):
    if "user" not in session:
        return redirect("/")

    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM school_name WHERE id=%s", (id,))
    db.commit()

    return redirect("/display")


from flask import Blueprint, request, redirect, session
import mysql.connector

main_bp = Blueprint("main", __name__)

# 🔥 Navbar (used everywhere)
NAVBAR = '''
<div style="background:#333;padding:10px;">
    <a href="/dashboard" style="color:white;margin-right:15px;">🏠 Dashboard</a>
    <a href="/enter" style="color:white;margin-right:15px;">➕ Add Data</a>
    <a href="/display" style="color:white;margin-right:15px;">📊 View Data</a>
    <a href="/logout" style="color:red;">🚪 Logout</a>
</div>
<hr>
'''

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="gobind",
        password="bijay@123",
        database="school"
    )

# 📝 ENTER
@main_bp.route("/enter", methods=["GET", "POST"])
def enter():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO school_name (name, address, phone_no) VALUES (%s, %s, %s)",
            (request.form["name"], request.form["address"], request.form["phone"])
        )
        db.commit()
        return redirect("/display")

    return NAVBAR + '''
        <h2>Add Data</h2>
        <form method="POST">
            Name: <input name="name"><br><br>
            Address: <input name="address"><br><br>
            Phone: <input name="phone"><br><br>
            <input type="submit">
        </form>
    '''

# 📊 DISPLAY
@main_bp.route("/display")
def display():
    if "user" not in session:
        return redirect("/")

    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM school_name")

    output = NAVBAR + "<h2>School Data</h2>"
    output += "<table border=1>"
    output += "<tr><th>ID</th><th>Name</th><th>Address</th><th>Phone</th><th>Action</th></tr>"

    for id, name, address, phone in cursor:
        output += f"""
        <tr>
            <td>{id}</td>
            <td>{name}</td>
            <td>{address}</td>
            <td>{phone}</td>
            <td>
                <a href='/edit/{id}'>Edit</a> |
                <a href='/delete/{id}'>Delete</a>
            </td>
        </tr>
        """

    output += "</table>"
    return output

# 🔴 DELETE
@main_bp.route("/delete/<int:id>")
def delete(id):
    if "user" not in session:
        return redirect("/")

    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM school_name WHERE id=%s", (id,))
    db.commit()

    return redirect("/display")

# 🟡 EDIT
@main_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if "user" not in session:
        return redirect("/")

    db = get_db()
    cursor = db.cursor()

    if request.method == "POST":
        cursor.execute(
            "UPDATE school_name SET name=%s, address=%s, phone_no=%s WHERE id=%s",
            (request.form["name"], request.form["address"], request.form["phone"], id)
        )
        db.commit()
        return redirect("/display")

    cursor.execute("SELECT * FROM school_name WHERE id=%s", (id,))
    row = cursor.fetchone()

    return NAVBAR + f"""
        <h2>Edit Data</h2>
        <form method="POST">
            Name: <input name="name" value="{row[1]}"><br><br>
            Address: <input name="address" value="{row[2]}"><br><br>
            Phone: <input name="phone" value="{row[3]}"><br><br>
            <input type="submit" value="Update">
        </form>
    """