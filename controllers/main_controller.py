from models.category_model import CategoryModel
from models.customer_model import CustomerModel
from models.invoice_model import InvoiceModel
from models.product_model import ProductModel
from models.user_model import UserModel


class MainController:
    def __init__(self):
        self.product_model = ProductModel()
        self.category_model = CategoryModel()
        self.customer_model = CustomerModel()
        self.invoice_model = InvoiceModel()
        self.user_model = UserModel()
        self.view = None
        self.current_user = None

    def set_view(self, view):
        self.view = view

    def login(self, username, password):
        user = self.user_model.authenticate(username, password)
        if user:
            self.current_user = user
            return user
        return None

    def logout(self):
        self.current_user = None
        if self.view:
            self.view.show_login()

    def seed_sample_customers(self):
        self.customer_model.seed_sample_customers()
        self.refresh_all()

    def refresh_all(self):
        if not self.view:
            return

        try:
            products = self.product_model.get_all_products()
            categories = self.category_model.get_all_categories()
            customers = self.customer_model.get_all_customers()
            invoices = self.invoice_model.get_invoices()
            users = self.user_model.get_all_users()
            revenue_daily = self.invoice_model.get_revenue_by_day()
            revenue_monthly = self.invoice_model.get_revenue_by_month()
            top_products = self.product_model.get_top_selling_products()
            total_revenue = sum(float(i.get("total_amount", 0) or 0) for i in invoices)
            low_stock = sum(1 for p in products if int(p.get("stock_quantity", 0) or 0) <= 5)
            dashboard_data = {
                "products": len(products),
                "categories": len(categories),
                "customers": len(customers),
                "invoices": len(invoices),
                "users": len(users),
                "revenue": total_revenue,
                "low_stock": low_stock,
                "revenue_daily": revenue_daily,
                "revenue_monthly": revenue_monthly,
                "top_products": top_products,
            }
            self.view.update_products(products)
            self.view.update_categories(categories)
            self.view.update_customers(customers)
            self.view.update_invoices(invoices)
            self.view.update_users(users)
            self.view.update_dashboard(dashboard_data)
        except Exception as exc:
            self.view.show_error("Lỗi tải dữ liệu", str(exc))

    def add_product(self, name, category_id, price, stock, unit="cái", status="active"):
        result = self.product_model.add_product(name, category_id, price, stock, unit, status)
        self.refresh_all()
        return result

    def update_product(self, product_id, name, category_id, price, stock, unit="cái", status="active"):
        result = self.product_model.update_product(product_id, name, category_id, price, stock, unit, status)
        self.refresh_all()
        return result

    def delete_product(self, product_id):
        result = self.product_model.delete_product(product_id)
        self.refresh_all()
        return result

    def add_category(self, name, description):
        result = self.category_model.add_category(name, description)
        self.refresh_all()
        return result

    def update_category(self, category_id, name, description):
        result = self.category_model.update_category(category_id, name, description)
        self.refresh_all()
        return result

    def delete_category(self, category_id):
        result = self.category_model.delete_category(category_id)
        self.refresh_all()
        return result

    def add_customer(self, name, phone=None, email=None, address=None):
        result = self.customer_model.add_customer(name, phone, email, address)
        self.refresh_all()
        return result

    def update_customer(self, customer_id, name, phone=None, email=None, address=None):
        result = self.customer_model.update_customer(customer_id, name, phone, email, address)
        self.refresh_all()
        return result

    def delete_customer(self, customer_id):
        result = self.customer_model.delete_customer(customer_id)
        self.refresh_all()
        return result

    def add_user(self, username, password, role="Staff"):
        result = self.user_model.create_user(username, password, role)
        self.refresh_all()
        return result

    def update_user(self, user_id, username, password=None, role="Staff"):
        result = self.user_model.update_user(user_id, username, password, role)
        self.refresh_all()
        return result

    def delete_user(self, user_id):
        result = self.user_model.delete_user(user_id)
        self.refresh_all()
        return result

    def create_invoice(self, customer_id, items):
        total_amount = sum(item["quantity"] * item["unit_price"] for item in items)
        invoice_id = self.invoice_model.create_invoice(customer_id, total_amount)
        if not invoice_id:
            return None

        for item in items:
            self.invoice_model.add_invoice_item(
                invoice_id,
                item["product_id"],
                item["quantity"],
                item["unit_price"],
            )

        self.refresh_all()
        return invoice_id

    def get_invoice_detail(self, invoice_id):
        return self.invoice_model.get_invoice_items(invoice_id)

    def run(self):
        if self.view:
            self.view.run()
