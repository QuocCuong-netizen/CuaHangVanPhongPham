import mysql.connector
from mysql.connector import Error


class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance.connection = None
        return cls._instance

    def _ensure_database_exists(self):
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
        )
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS stationery_store")
        conn.commit()
        cursor.close()
        conn.close()

    def _ensure_schema_exists(self):
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="stationery_store",
        )
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL,
                role ENUM('Admin', 'Staff') DEFAULT 'Staff',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        cursor.execute(
            "INSERT IGNORE INTO users (username, password, role) VALUES ('admin', 'admin123', 'Admin')"
        )
        cursor.execute(
            "INSERT IGNORE INTO users (username, password, role) VALUES ('staff', 'staff123', 'Staff')"
        )
        conn.commit()
        cursor.close()
        conn.close()

    def connect(self):
        try:
            if self.connection is None or not self.connection.is_connected():
                try:
                    self.connection = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="",
                        database="stationery_store",
                    )
                except Error as db_error:
                    if getattr(db_error, "errno", None) == 1049:
                        self._ensure_database_exists()
                        self.connection = mysql.connector.connect(
                            host="localhost",
                            user="root",
                            password="",
                            database="stationery_store",
                        )
                    else:
                        raise

                self._ensure_schema_exists()
            return self.connection
        except Error as e:
            print(f"Lỗi kết nối MySQL: {e}")
            return None

    def execute_query(self, query, params=None):
        conn = self.connect()
        if not conn:
            return None

        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            conn.commit()
            return cursor
        except Error as e:
            conn.rollback()
            print(f"Lỗi thực thi truy vấn: {e}")
            cursor.close()
            return None

    def fetch_all(self, query, params=None):
        conn = self.connect()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy dữ liệu: {e}")
            return []
        finally:
            cursor.close()

    def fetch_one(self, query, params=None):
        conn = self.connect()
        if not conn:
            return None

        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            return cursor.fetchone()
        except Error as e:
            print(f"Lỗi lấy 1 bản ghi: {e}")
            return None
        finally:
            cursor.close()
