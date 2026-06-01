from models.database import Database


class CategoryModel:
    def __init__(self):
        self.db = Database()

    def get_all_categories(self):
        query = "SELECT id, name, description FROM categories ORDER BY id DESC"
        return self.db.fetch_all(query)

    def add_category(self, name, description):
        query = "INSERT INTO categories (name, description) VALUES (%s, %s)"
        return self.db.execute_query(query, (name, description))

    def update_category(self, category_id, name, description):
        query = "UPDATE categories SET name=%s, description=%s WHERE id=%s"
        return self.db.execute_query(query, (name, description, category_id))

    def delete_category(self, category_id):
        query = "DELETE FROM categories WHERE id=%s"
        return self.db.execute_query(query, (category_id,))
