import sqlite3
import pandas as pd
import os

class DataService:
    def __init__(self, db_path):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def get_sales(self):
        conn = self.get_connection()
        df = pd.read_sql_query("SELECT * FROM sales", conn)
        conn.close()
        return df

    def add_sale(self, destination, package, revenue, booking_date):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO sales (destination, package, revenue, booking_date) VALUES (?, ?, ?, ?)',
                       (destination, package, revenue, booking_date))
        conn.commit()
        conn.close()

    def get_customers(self):
        conn = self.get_connection()
        df = pd.read_sql_query("SELECT * FROM customers", conn)
        conn.close()
        return df

    def get_reviews(self):
        conn = self.get_connection()
        df = pd.read_sql_query("SELECT * FROM reviews", conn)
        conn.close()
        return df

    def add_booking(self, dalani_id, customer_name, destination, amount, status):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO bookings (dalani_booking_id, customer_name, destination, amount, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (dalani_id, customer_name, destination, amount, status))
        conn.commit()
        conn.close()
