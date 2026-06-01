import mysql.connector
from mysql.connector import Error


DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
}


def create_database():
    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS stationery_store")
            cursor.execute("USE stationery_store")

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
                """
                CREATE TABLE IF NOT EXISTS categories (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL UNIQUE,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS products (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    category_id INT,
                    price DECIMAL(10, 2) NOT NULL DEFAULT 0,
                    stock_quantity INT NOT NULL DEFAULT 0,
                    unit VARCHAR(50) DEFAULT 'cái',
                    status ENUM('active', 'inactive') DEFAULT 'active',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
                )
                """
            )

            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS customers (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    phone VARCHAR(20),
                    email VARCHAR(255),
                    address TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS invoices (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    customer_id INT,
                    total_amount DECIMAL(12, 2) NOT NULL DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE SET NULL
                )
                """
            )

            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS invoice_items (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    invoice_id INT NOT NULL,
                    product_id INT NOT NULL,
                    quantity INT NOT NULL,
                    unit_price DECIMAL(12, 2) NOT NULL,
                    FOREIGN KEY (invoice_id) REFERENCES invoices(id) ON DELETE CASCADE,
                    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
                )
                """
            )

            cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('admin', 'admin123', 'Admin')")
            cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('staff', 'staff123', 'Staff')")
            cursor.execute("SELECT COUNT(*) FROM customers")
            count = cursor.fetchone()[0]
            if count == 0:
                customer_model_seed = [
                    ("Nguyễn Văn An", "0901000001", "an.nguyen@example.com", "Quận 1, TP.HCM"),
                    ("Trần Thị Bình", "0901000002", "binh.tran@example.com", "Quận 3, TP.HCM"),
                    ("Lê Quốc Cường", "0901000003", "cuong.le@example.com", "Thủ Đức, TP.HCM"),
                    ("Phạm Thu Dung", "0901000004", "dung.pham@example.com", "Bình Thạnh, TP.HCM"),
                    ("Hoàng Minh Đức", "0901000005", "duc.hoang@example.com", "Gò Vấp, TP.HCM"),
                    ("Võ Thị Em", "0901000006", "em.vo@example.com", "Tân Bình, TP.HCM"),
                    ("Đặng Gia Hưng", "0901000007", "hung.dang@example.com", "Quận 7, TP.HCM"),
                    ("Bùi Ngọc Lan", "0901000008", "lan.bui@example.com", "Phú Nhuận, TP.HCM"),
                    ("Đỗ Thành Long", "0901000009", "long.do@example.com", "Quận 5, TP.HCM"),
                    ("Ngô Thùy Trang", "0901000010", "trang.ngo@example.com", "Quận 10, TP.HCM"),
                ]
                cursor.executemany(
                    "INSERT INTO customers (name, phone, email, address) VALUES (%s, %s, %s, %s)",
                    customer_model_seed,
                )

            connection.commit()
            print("Cơ sở dữ liệu và bảng đã được tạo thành công.")

    except Error as e:
        print(f"Lỗi khi khởi tạo MySQL: {e}")
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    create_database()
