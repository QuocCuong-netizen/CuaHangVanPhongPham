from models.database import Database


class CustomerModel:
    def __init__(self):
        self.db = Database()

    def get_all_customers(self):
        query = "SELECT id, name, phone, email, address FROM customers ORDER BY id DESC"
        return self.db.fetch_all(query)

    def add_customer(self, name, phone=None, email=None, address=None):
        query = "INSERT INTO customers (name, phone, email, address) VALUES (%s, %s, %s, %s)"
        return self.db.execute_query(query, (name, phone, email, address))

    def update_customer(self, customer_id, name, phone=None, email=None, address=None):
        query = "UPDATE customers SET name=%s, phone=%s, email=%s, address=%s WHERE id=%s"
        return self.db.execute_query(query, (name, phone, email, address, customer_id))

    def delete_customer(self, customer_id):
        query = "DELETE FROM customers WHERE id=%s"
        return self.db.execute_query(query, (customer_id,))

    def seed_sample_customers(self):
        samples = [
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
        query = "INSERT IGNORE INTO customers (name, phone, email, address) VALUES (%s, %s, %s, %s)"
        for sample in samples:
            self.db.execute_query(query, sample)
