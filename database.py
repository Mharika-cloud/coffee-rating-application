import sqlite3
import os

DB_NAME = "coffee_rating.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS coffee (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            description TEXT,
            image TEXT,
            votes INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    
    # Check if empty, then seed
    c.execute("SELECT COUNT(*) FROM coffee")
    count = c.fetchone()[0]
    
    if count == 0:
        seed_data(c)
        conn.commit()
        
    conn.close()

def seed_data(cursor):
    seed_coffees = [
        ("Ethiopian Yirgacheffe", "A bright, light-bodied coffee with floral and citrus notes.", "assets/ethiopian.png", 125),
        ("Sumatra Mandheling", "Earthy and intense dark roast with a syrupy body.", "assets/sumatra.png", 89),
        ("Cold Brew Nitro", "Smooth, creamy, and chilled to perfection with a thick foamy head.", "assets/cold_brew.png", 210),
        ("Vanilla Latte", "Classic espresso combined with steamed milk and sweet vanilla syrup.", "assets/vanilla_latte.png", 156),
        ("Mexican Chiapas", "Medium roast with a balanced profile of chocolate and nutty flavors.", "assets/mexican.png", 92),
        ("Cappuccino", "Rich espresso layered with a deep, thick froth of steamed milk.", "assets/cappuccino.png", 175)
    ]
    cursor.executemany("INSERT INTO coffee (name, description, image, votes) VALUES (?, ?, ?, ?)", seed_coffees)

def get_all_coffees(sort_by="popularity"):
    conn = get_connection()
    c = conn.cursor()
    if sort_by == "popularity":
        c.execute("SELECT * FROM coffee ORDER BY votes DESC")
    else:
        c.execute("SELECT * FROM coffee ORDER BY name ASC")
    data = c.fetchall()
    conn.close()
    
    return [
        {"id": row[0], "name": row[1], "description": row[2], "image": row[3], "votes": row[4]}
        for row in data
    ]

def add_coffee(name, description, image_path):
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO coffee (name, description, image, votes) VALUES (?, ?, ?, 0)", (name, description, image_path))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False # Duplicate name
    finally:
        conn.close()
    return success

def delete_coffee(coffee_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM coffee WHERE id = ?", (coffee_id,))
    conn.commit()
    conn.close()

def update_vote(coffee_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE coffee SET votes = votes + 1 WHERE id = ?", (coffee_id,))
    conn.commit()
    conn.close()

def reset_all_votes():
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE coffee SET votes = 0")
    conn.commit()
    conn.close()

def get_total_votes():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT SUM(votes) FROM coffee")
    total = c.fetchone()[0]
    conn.close()
    return total if total else 0

def get_highest_rated():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT name, votes FROM coffee ORDER BY votes DESC LIMIT 1")
    highest = c.fetchone()
    conn.close()
    if highest:
        return {"name": highest[0], "votes": highest[1]}
    return None
