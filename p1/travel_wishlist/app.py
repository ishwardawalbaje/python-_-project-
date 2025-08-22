from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_FILE = 'data.db'

# ---------------- Database Initialization ----------------
def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS places (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                location TEXT NOT NULL,
                latitude REAL,
                longitude REAL,
                notes TEXT
            )
        ''')
        conn.commit()

init_db()

# ---------------- Predefined India City Coordinates ----------------
INDIA_CITIES = {
    "Delhi": (28.6139, 77.2090),
    "Mumbai": (19.0760, 72.8777),
    "Bengaluru": (12.9716, 77.5946),
    "Kolkata": (22.5726, 88.3639),
    "Chennai": (13.0827, 80.2707),
    "Hyderabad": (17.3850, 78.4867),
    "Pune": (18.5204, 73.8567),
    "Jaipur": (26.9124, 75.7873),
    "Ahmedabad": (23.0225, 72.5714),
    "Goa": (15.2993, 74.1240)
}

# ---------------- Home ----------------
@app.route('/')
def index():
    return render_template('index.html')

# ---------------- Add Place ----------------
@app.route('/add', methods=['GET', 'POST'])
def add_place():
    if request.method == 'POST':
        name = request.form.get('name')
        city = request.form.get('location')
        notes = request.form.get('notes')

        # Automatic lat/lng from predefined India cities
        latitude, longitude = INDIA_CITIES.get(city, (20.5937, 78.9629))  # fallback India center

        with sqlite3.connect(DB_FILE) as conn:
            c = conn.cursor()
            c.execute(
                "INSERT INTO places (name, location, latitude, longitude, notes) VALUES (?, ?, ?, ?, ?)",
                (name, city, latitude, longitude, notes)
            )
            conn.commit()
        return redirect(url_for('wishlist'))

    # Pass the list of cities to template for dropdown
    return render_template('add_place.html', cities=list(INDIA_CITIES.keys()))

# ---------------- Wishlist ----------------
@app.route('/wishlist')
def wishlist():
    with sqlite3.connect(DB_FILE) as conn:
        c = conn.cursor()
        c.execute("SELECT * FROM places")
        places = c.fetchall()
    return render_template('wishlist.html', places=places)

# ---------------- Delete Place ----------------
@app.route('/delete/<int:place_id>')
def delete_place(place_id):
    with sqlite3.connect(DB_FILE) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM places WHERE id=?", (place_id,))
        conn.commit()
    return redirect(url_for('wishlist'))

# ---------------- Run App ----------------
if __name__ == '__main__':
    app.run(debug=True)
