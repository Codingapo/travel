import sqlite3
import os
import random
from datetime import datetime, timedelta

def init_db():
    db_path = os.path.join(os.path.dirname(__file__), 'travelintel.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create sales table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        destination TEXT NOT NULL,
        package TEXT NOT NULL,
        revenue REAL NOT NULL,
        booking_date DATE NOT NULL
    )
    ''')

    # Create customers table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        country TEXT NOT NULL,
        spending REAL NOT NULL
    )
    ''')

    # Create reviews table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        rating INTEGER NOT NULL,
        review_text TEXT NOT NULL
    )
    ''')

    # Create bookings table for Dalani integration
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        dalani_booking_id TEXT UNIQUE,
        customer_name TEXT,
        destination TEXT,
        amount REAL,
        status TEXT,
        received_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        processed_at TIMESTAMP
    )
    ''')

    # Populate sample data
    destinations = ['Paris', 'Tokyo', 'New York', 'London', 'Dubai', 'Bali', 'Rome', 'Sydney']
    packages = ['Luxury', 'Economy', 'Adventure', 'Family', 'Honeymoon']
    countries = ['USA', 'UK', 'France', 'Germany', 'Japan', 'Australia', 'Canada', 'Italy']

    # Sample Sales
    for i in range(100):
        dest = random.choice(destinations)
        pkg = random.choice(packages)
        rev = random.uniform(500, 5000)
        date = (datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d')
        cursor.execute('INSERT INTO sales (destination, package, revenue, booking_date) VALUES (?, ?, ?, ?)',
                       (dest, pkg, rev, date))

    # Sample Customers
    for i in range(50):
        name = f"Customer {i+1}"
        age = random.randint(18, 75)
        country = random.choice(countries)
        spending = random.uniform(1000, 20000)
        cursor.execute('INSERT INTO customers (name, age, country, spending) VALUES (?, ?, ?, ?)',
                       (name, age, country, spending))

    # Sample Reviews
    for i in range(20):
        rating = random.randint(1, 5)
        review_text = f"This was a {random.choice(['great', 'good', 'average', 'poor', 'excellent'])} experience."
        cursor.execute('INSERT INTO reviews (rating, review_text) VALUES (?, ?)', (rating, review_text))

    conn.commit()
    conn.close()
    print(f"Database initialized at {db_path}")

if __name__ == '__main__':
    init_db()
