from models.database import Database


class ProductModel:
    def __init__(self):
        self.db = Database()

    def get_all_products(self):
        query = """
            SELECT p.id, p.name, p.price, p.stock_quantity, c.name AS category_name
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            ORDER BY p.id DESC
        """
        return self.db.fetch_all(query)

    def get_product_by_name(self, name):
        query = """
            SELECT p.id, p.name, p.price, p.stock_quantity, p.unit, p.status, c.name AS category_name
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            WHERE p.name = %s
            LIMIT 1
        """
        return self.db.fetch_one(query, (name,))

    def add_product(self, name, category_id, price, stock, unit="cái", status="active"):
        query = """
            INSERT INTO products (name, category_id, price, stock_quantity, unit, status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (name, category_id, price, stock, unit, status)
        return self.db.execute_query(query, params)

    def update_product(self, product_id, name, category_id, price, stock, unit="cái", status="active"):
        query = """
            UPDATE products
            SET name=%s, category_id=%s, price=%s, stock_quantity=%s, unit=%s, status=%s
            WHERE id=%s
        """
        params = (name, category_id, price, stock, unit, status, product_id)
        return self.db.execute_query(query, params)

    def delete_product(self, product_id):
        query = "DELETE FROM products WHERE id=%s"
        return self.db.execute_query(query, (product_id,))

    def get_top_selling_products(self, limit=5):
        query = """
            SELECT p.name, SUM(ii.quantity) AS total_sold
            FROM invoice_items ii
            JOIN products p ON ii.product_id = p.id
            GROUP BY p.id, p.name
            ORDER BY total_sold DESC
            LIMIT %s
        """
        return self.db.fetch_all(query, (limit,))
