# ============================================================
# db_config.py
# Database Configuration for Courier & Parcel Tracking System
# ============================================================

import mysql.connector
from mysql.connector import Error

# ── Database connection settings ────────────────────────────
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",        # Change to your MySQL username
    "password": "",            # Change to your MySQL password
    "database": "courier_tracking_db",
    "port":     3306
}


def get_connection():
    """
    Establish and return a MySQL database connection.
    Raises an error dialog if connection fails.
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            return conn
    except Error as e:
        raise ConnectionError(
            f"❌ Cannot connect to MySQL database!\n\n"
            f"Error: {e}\n\n"
            f"Please ensure:\n"
            f"  1. MySQL server is running\n"
            f"  2. Credentials in db_config.py are correct\n"
            f"  3. Database 'courier_tracking_db' exists\n"
            f"     (Run database/courier_db.sql to create it)"
        )
