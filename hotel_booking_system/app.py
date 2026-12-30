from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_NAME = "hotel.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            guest_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            room_type TEXT NOT NULL,
            check_in TEXT NOT NULL,
            check_out TEXT NOT NULL,
            guests INTEGER NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/book", methods=["GET", "POST"])
def book():
    if request.method == "POST":
        name = request.form.get("guest_name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        room = request.form.get("room_type", "")
        check_in = request.form.get("check_in", "")
        check_out = request.form.get("check_out", "")
        guests = request.form.get("guests", "1")

        try:
            guests = int(guests)
            start = date.fromisoformat(check_in)
            end = date.fromisoformat(check_out)
        except (ValueError, TypeError):
            flash("Please enter valid booking details.", "error")
            return redirect(url_for("book"))

        if not all([name, email, phone, room, check_in, check_out]):
            flash("All fields are required.", "error")
            return redirect(url_for("book"))
        if start < date.today() or end <= start or guests < 1 or guests > 6:
            flash("Please choose valid dates and a guest count between 1 and 6.", "error")
            return redirect(url_for("book"))

        conn = get_db()
        conn.execute("""
            INSERT INTO bookings
            (guest_name, email, phone, room_type, check_in, check_out, guests, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, email, phone, room, check_in, check_out, guests,
              datetime.now().strftime("%Y-%m-%d %H:%M")))
        conn.commit()
        conn.close()
        flash("Your booking request has been saved successfully!", "success")
        return redirect(url_for("bookings"))

    return render_template("book.html", today=date.today().isoformat())

@app.route("/bookings")
def bookings():
    conn = get_db()
    rows = conn.execute("SELECT * FROM bookings ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("bookings.html", bookings=rows)

@app.route("/cancel/<int:booking_id>", methods=["POST"])
def cancel_booking(booking_id):
    conn = get_db()
    conn.execute("DELETE FROM bookings WHERE id = ?", (booking_id,))
    conn.commit()
    conn.close()
    flash("Booking record deleted.", "success")
    return redirect(url_for("bookings"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
