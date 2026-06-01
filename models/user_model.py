import hashlib

from models.database import Database


class UserModel:
    def __init__(self):
        self.db = Database()

    @staticmethod
    def _hash_password(password):
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def authenticate(self, username, password):
        query = "SELECT id, username, password, role FROM users WHERE username=%s LIMIT 1"
        user = self.db.fetch_one(query, (username,))
        if not user:
            return None

        if user["password"] == password or user["password"] == self._hash_password(password):
            return {
                "id": user["id"],
                "username": user["username"],
                "role": user["role"],
            }
        return None

    def get_all_users(self):
        query = "SELECT id, username, role, created_at FROM users ORDER BY id DESC"
        return self.db.fetch_all(query)

    def create_user(self, username, password, role="Staff"):
        query = "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)"
        return self.db.execute_query(query, (username, self._hash_password(password), role))

    def update_user(self, user_id, username, password=None, role="Staff"):
        if password:
            query = "UPDATE users SET username=%s, password=%s, role=%s WHERE id=%s"
            params = (username, self._hash_password(password), role, user_id)
        else:
            query = "UPDATE users SET username=%s, role=%s WHERE id=%s"
            params = (username, role, user_id)
        return self.db.execute_query(query, params)

    def delete_user(self, user_id):
        query = "DELETE FROM users WHERE id=%s"
        return self.db.execute_query(query, (user_id,))
