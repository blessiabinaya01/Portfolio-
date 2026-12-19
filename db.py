import os
import time
import mysql.connector
from mysql.connector import pooling

_pool = None

def get_pool():
    global _pool
    if _pool is None:
        _pool = pooling.MySQLConnectionPool(
            pool_name="portfolio_pool",
            pool_size=5,
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "portfolio_user"),
            password=os.getenv("DB_PASSWORD", "portfolio_dev_password"),
            database=os.getenv("DB_NAME", "portfolio"),
            autocommit=True
        )
    return _pool

def get_connection():
    return get_pool().get_connection()

def initialize_database():
    last_error = None
    for attempt in range(15):
        try:
            connection = get_connection()
            cursor = connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS contacts (
                    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(80) NOT NULL,
                    email VARCHAR(120) NOT NULL,
                    message TEXT NOT NULL,
                    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.close()
            connection.close()
            print("Connected to MySQL; contacts table is ready.")
            return
        except mysql.connector.Error as error:
            last_error = error
            print(f"Waiting for MySQL ({attempt + 1}/15): {error}")
            time.sleep(3)
    raise RuntimeError(f"Could not connect to MySQL: {last_error}")
