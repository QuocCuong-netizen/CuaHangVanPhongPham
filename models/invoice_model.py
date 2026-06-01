from models.database import Database


class InvoiceModel:
    def __init__(self):
        self.db = Database()

    def get_invoices(self):
        query = """
            SELECT i.id, i.total_amount, i.created_at, c.name AS customer_name
            FROM invoices i
            LEFT JOIN customers c ON i.customer_id = c.id
            ORDER BY i.id DESC
        """
        return self.db.fetch_all(query)

    def get_revenue_by_day(self):
        query = """
            SELECT DATE(created_at) AS period, SUM(total_amount) AS total_revenue
            FROM invoices
            GROUP BY DATE(created_at)
            ORDER BY period ASC
        """
        return self.db.fetch_all(query)

    def get_revenue_by_month(self):
        query = """
            SELECT DATE_FORMAT(created_at, '%%Y-%%m') AS period, SUM(total_amount) AS total_revenue
            FROM invoices
            GROUP BY DATE_FORMAT(created_at, '%%Y-%%m')
            ORDER BY period ASC
        """
        return self.db.fetch_all(query)

    def create_invoice(self, customer_id, total_amount):
        query = "INSERT INTO invoices (customer_id, total_amount) VALUES (%s, %s)"
        result = self.db.execute_query(query, (customer_id, total_amount))
        if result:
            return result.lastrowid
        return None

    def add_invoice_item(self, invoice_id, product_id, quantity, unit_price):
        query = """
            INSERT INTO invoice_items (invoice_id, product_id, quantity, unit_price)
            VALUES (%s, %s, %s, %s)
        """
        return self.db.execute_query(query, (invoice_id, product_id, quantity, unit_price))

    def get_invoice_items(self, invoice_id):
        query = """
            SELECT ii.id, p.name AS product_name, ii.quantity, ii.unit_price,
                   (ii.quantity * ii.unit_price) AS line_total
            FROM invoice_items ii
            JOIN products p ON ii.product_id = p.id
            WHERE ii.invoice_id = %s
        """
        return self.db.fetch_all(query, (invoice_id,))

    def delete_invoice(self, invoice_id):
        query = "DELETE FROM invoices WHERE id=%s"
        return self.db.execute_query(query, (invoice_id,))
