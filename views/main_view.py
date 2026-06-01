import tkinter as tk
from tkinter import messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class MainView(tk.Tk):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("Quản lý cửa hàng văn phòng phẩm")
        self.geometry("1440x900")
        self.minsize(1320, 800)
        self.configure(bg="#F4F7FB")

        self.colors = {
            "bg": "#F4F7FB",
            "surface": "#FFFFFF",
            "surface_2": "#F8FAFC",
            "primary": "#2563EB",
            "primary_dark": "#1D4ED8",
            "text": "#0F172A",
            "muted": "#64748B",
            "border": "#D9E2EC",
            "success": "#16A34A",
            "row_alt": "#F8FAFC",
            "row_hover": "#E8F1FF",
        }

        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self._setup_styles()

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        self.login_frame = None
        self.app_frame = None
        self.frames = {}
        self.category_options = []
        self.category_name_to_id = {}
        self.customer_options = []
        self.customer_name_to_id = {}
        self.product_options = []
        self.product_name_to_data = {}
        self._build_login()
        self._build_app()
        self.show_login()

    def _setup_styles(self):
        c = self.colors
        self.style.configure("App.TFrame", background=c["bg"])
        self.style.configure("Card.TFrame", background=c["surface"], borderwidth=1, relief="solid")
        self.style.configure("Sidebar.TFrame", background="#0F172A")
        self.style.configure("SidebarTitle.TLabel", background="#0F172A", foreground="#FFFFFF", font=("Segoe UI", 18, "bold"))
        self.style.configure("SidebarText.TLabel", background="#0F172A", foreground="#CBD5E1")
        self.style.configure("PageTitle.TLabel", background=c["bg"], foreground=c["text"], font=("Segoe UI", 22, "bold"))
        self.style.configure("SectionTitle.TLabel", background=c["bg"], foreground=c["text"], font=("Segoe UI", 16, "bold"))
        self.style.configure("Subtle.TLabel", background=c["bg"], foreground=c["muted"])
        self.style.configure("CardTitle.TLabel", background=c["surface"], foreground=c["text"], font=("Segoe UI", 12, "bold"))
        self.style.configure("CardValue.TLabel", background=c["surface"], foreground=c["primary"], font=("Segoe UI", 20, "bold"))
        self.style.configure("Stats.TLabel", background=c["surface"], foreground=c["muted"], font=("Segoe UI", 10))
        self.style.configure("TButton", padding=(12, 8), font=("Segoe UI", 10), borderwidth=0)
        self.style.map("TButton", background=[("active", c["primary_dark"]), ("!active", c["primary"])], foreground=[("disabled", "#94A3B8"), ("!disabled", "#FFFFFF")])
        self.style.configure("Sidebar.TButton", background="#1E293B", foreground="#FFFFFF", padding=(14, 10), borderwidth=0, focusthickness=0)
        self.style.map("Sidebar.TButton", background=[("active", c["primary"]), ("!active", "#1E293B")])
        self.style.configure("Accent.TButton", background=c["primary"], foreground="#FFFFFF", padding=(14, 10))
        self.style.map("Accent.TButton", background=[("active", c["primary_dark"]), ("!active", c["primary"])])
        self.style.configure("TEntry", fieldbackground="#FFFFFF", bordercolor=c["border"], relief="flat", padding=8)
        self.style.configure("TCombobox", fieldbackground="#FFFFFF", selectbackground="#FFFFFF", padding=6)
        self.style.configure("Treeview", background="#FFFFFF", fieldbackground="#FFFFFF", foreground=c["text"], bordercolor=c["border"], rowheight=34)
        self.style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#E2E8F0", foreground=c["text"], padding=(10, 8))
        self.style.map("Treeview", background=[("selected", c["primary"])] , foreground=[("selected", "#FFFFFF")])
        self.style.configure("TLabelframe", background=c["bg"], bordercolor=c["border"])
        self.style.configure("TLabelframe.Label", background=c["bg"], foreground=c["text"], font=("Segoe UI", 11, "bold"))

    def _card(self, parent, **kwargs):
        frame = ttk.Frame(parent, style="Card.TFrame", padding=kwargs.pop("padding", 16), **kwargs)
        return frame

    def _tree_container(self, parent):
        container = self._card(parent, padding=0)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(0, weight=1)
        tree_frame = ttk.Frame(container, style="Card.TFrame")
        tree_frame.grid(row=0, column=0, sticky="nsew")
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        return container, tree_frame

    def _make_tree(self, parent, columns, headings):
        tree = ttk.Treeview(parent, columns=columns, show="headings", style="Modern.Treeview")
        tree.tag_configure("odd", background=self.colors["surface"])
        tree.tag_configure("even", background=self.colors["row_alt"])
        tree.tag_configure("hover", background=self.colors["row_hover"])
        for col, (heading, width, anchor) in headings.items():
            tree.heading(col, text=heading)
            tree.column(col, width=width, anchor=anchor, stretch=True)
        vsb = ttk.Scrollbar(parent, orient="vertical", command=tree.yview)
        hsb = ttk.Scrollbar(parent, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        return tree

    def _build_login(self):
        self.login_frame = ttk.Frame(self, padding=0, style="App.TFrame")
        self.login_frame.grid(row=0, column=0, sticky="nsew")
        self.login_frame.columnconfigure(0, weight=1)
        self.login_frame.rowconfigure(0, weight=1)

        wrapper = ttk.Frame(self.login_frame, style="App.TFrame")
        wrapper.grid(row=0, column=0, sticky="nsew")
        wrapper.columnconfigure(0, weight=1)
        wrapper.rowconfigure(0, weight=1)

        card = self._card(wrapper, padding=28)
        card.place(relx=0.5, rely=0.5, anchor="center")
        card.configure(width=430)
        card.columnconfigure(0, weight=1)
        card.columnconfigure(1, weight=1)

        ttk.Label(card, text="Quản lý cửa hàng văn phòng phẩm", style="PageTitle.TLabel").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))
        ttk.Label(card, text="Đăng nhập để tiếp tục", style="Subtle.TLabel").grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 18))
        ttk.Label(card, text="Tên đăng nhập", style="CardTitle.TLabel").grid(row=2, column=0, sticky="w", pady=(0, 6))
        ttk.Label(card, text="Mật khẩu", style="CardTitle.TLabel").grid(row=4, column=0, sticky="w", pady=(12, 6))
        self.login_username = tk.StringVar()
        self.login_password = tk.StringVar()
        ttk.Entry(card, textvariable=self.login_username, width=34).grid(row=3, column=0, columnspan=2, sticky="ew")
        ttk.Entry(card, textvariable=self.login_password, width=34, show="*").grid(row=5, column=0, columnspan=2, sticky="ew")
        ttk.Button(card, text="Đăng nhập", style="Accent.TButton", command=self._do_login).grid(row=6, column=0, columnspan=2, sticky="ew", pady=(18, 8))
        ttk.Label(card, text="Admin mặc định: admin / admin123", style="Stats.TLabel").grid(row=7, column=0, columnspan=2, sticky="w")

    def _build_app(self):
        self.app_frame = ttk.Frame(self, style="App.TFrame")
        self.app_frame.grid(row=0, column=0, sticky="nsew")
        self.app_frame.columnconfigure(1, weight=1)
        self.app_frame.rowconfigure(0, weight=1)
        self._build_sidebar()
        self._build_content()
        self._build_statusbar()

    def _nav_button(self, parent, text, command):
        return ttk.Button(parent, text=text, style="Sidebar.TButton", command=command)

    def _build_sidebar(self):
        sidebar = ttk.Frame(self.app_frame, padding=18, style="Sidebar.TFrame", width=250)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)
        ttk.Label(sidebar, text="STATIONERY STORE", style="SidebarTitle.TLabel").pack(anchor="w", pady=(4, 2))
        ttk.Label(sidebar, text="Hệ thống quản lý bán hàng", style="SidebarText.TLabel").pack(anchor="w", pady=(0, 18))
        self.role_label = ttk.Label(sidebar, text="", style="SidebarText.TLabel", font=("Segoe UI", 11, "bold"))
        self.role_label.pack(anchor="w", pady=(0, 16))

        self.btn_dashboard = self._nav_button(sidebar, "Tổng quan", lambda: self.show_frame("dashboard"))
        self.btn_products = self._nav_button(sidebar, "Sản phẩm", lambda: self.show_frame("products"))
        self.btn_categories = self._nav_button(sidebar, "Danh mục", lambda: self.show_frame("categories"))
        self.btn_customers = self._nav_button(sidebar, "Khách hàng", lambda: self.show_frame("customers"))
        self.btn_invoices = self._nav_button(sidebar, "Hóa đơn", lambda: self.show_frame("invoices"))
        self.btn_sales = self._nav_button(sidebar, "Bán hàng", lambda: self.show_frame("sales"))
        self.btn_users = self._nav_button(sidebar, "Nhân viên", lambda: self.show_frame("users"))
        self.btn_refresh = self._nav_button(sidebar, "Làm mới dữ liệu", self.controller.refresh_all)
        self.btn_seed_customers = self._nav_button(sidebar, "Tạo 10 KH mẫu", self.controller.seed_sample_customers)
        self.btn_logout = self._nav_button(sidebar, "Đăng xuất", self.controller.logout)
        for btn in [self.btn_dashboard, self.btn_products, self.btn_categories, self.btn_customers, self.btn_invoices, self.btn_sales, self.btn_users, self.btn_refresh, self.btn_seed_customers, self.btn_logout]:
            btn.pack(fill="x", pady=5)

    def _build_content(self):
        self.main_content = ttk.Frame(self.app_frame, padding=18, style="App.TFrame")
        self.main_content.grid(row=0, column=1, sticky="nsew")
        self.main_content.columnconfigure(0, weight=1)
        self.main_content.rowconfigure(0, weight=1)
        self._build_dashboard()
        self._build_products()
        self._build_categories()
        self._build_customers()
        self._build_invoices()
        self._build_users()
        self._build_sales()

    def _page_frame(self):
        frame = ttk.Frame(self.main_content, style="App.TFrame")
        frame.grid(row=0, column=0, sticky="nsew")
        frame.columnconfigure(0, weight=1)
        return frame

    def _build_dashboard(self):
        frame = self._page_frame()
        ttk.Label(frame, text="Tổng quan hệ thống", style="PageTitle.TLabel").pack(anchor="w")
        ttk.Label(frame, text="Theo dõi hiệu quả bán hàng và tình trạng tồn kho theo thời gian thực.", style="Subtle.TLabel").pack(anchor="w", pady=(4, 14))
        self.dashboard_summary = ttk.Label(frame, text="Đang tải dữ liệu...", style="SectionTitle.TLabel")
        self.dashboard_summary.pack(anchor="w", pady=(0, 14))

        stats = ttk.Frame(frame, style="App.TFrame")
        stats.pack(fill="x", pady=(0, 16))
        stats.columnconfigure((0, 1, 2, 3), weight=1)
        self.stat_cards = {}
        for idx, (key, title) in enumerate([
            ("products", "Sản phẩm"),
            ("categories", "Danh mục"),
            ("invoices", "Hóa đơn"),
            ("revenue", "Doanh thu"),
        ]):
            card = self._stat_card(stats, title, "0")
            card.grid(row=0, column=idx, sticky="nsew", padx=8)
            self.stat_cards[key] = card

        lower = ttk.Frame(frame, style="App.TFrame")
        lower.pack(fill="both", expand=True)
        lower.columnconfigure(0, weight=1)
        lower.columnconfigure(1, weight=1)
        lower.rowconfigure(0, weight=1)
        ttk.Label(lower, text="Doanh thu theo ngày/tháng", style="SectionTitle.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 8))
        ttk.Label(lower, text="Top sản phẩm bán chạy", style="SectionTitle.TLabel").grid(row=0, column=1, sticky="w", pady=(0, 8))
        self.revenue_chart_frame = self._card(lower, padding=10)
        self.revenue_chart_frame.grid(row=1, column=0, sticky="nsew", padx=(0, 10))
        self.top_products_chart_frame = self._card(lower, padding=10)
        self.top_products_chart_frame.grid(row=1, column=1, sticky="nsew", padx=(10, 0))
        self.frames["dashboard"] = frame

    def _stat_card(self, parent, title, value):
        card = self._card(parent, padding=16)
        card.columnconfigure(0, weight=1)
        ttk.Label(card, text=title, style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        value_label = ttk.Label(card, text=value, style="CardValue.TLabel")
        value_label.grid(row=1, column=0, sticky="w", pady=(10, 2))
        return value_label

    def _toolbar(self, parent, buttons):
        toolbar = ttk.Frame(parent, style="App.TFrame")
        toolbar.pack(anchor="w", pady=(0, 12))
        for text, cmd in buttons:
            ttk.Button(toolbar, text=text, command=cmd).pack(side="left", padx=4)
        return toolbar

    def _list_page(self, title, toolbar_buttons, tree_columns, headings):
        frame = self._page_frame()
        ttk.Label(frame, text=title, style="PageTitle.TLabel").pack(anchor="w")
        ttk.Label(frame, text="Quản lý dữ liệu với các thao tác thêm, sửa, xóa rõ ràng.", style="Subtle.TLabel").pack(anchor="w", pady=(4, 12))
        self._toolbar(frame, toolbar_buttons)
        table_card = self._card(frame, padding=10)
        table_card.pack(fill="both", expand=True)
        table_card.columnconfigure(0, weight=1)
        table_card.rowconfigure(0, weight=1)
        tree = self._make_tree(table_card, tree_columns, headings)
        return frame, tree

    def _build_products(self):
        frame, tree = self._list_page(
            "Quản lý sản phẩm",
            [("Thêm", self._add_product_dialog), ("Sửa", self._edit_product_dialog), ("Xóa", self._delete_product), ("Tải lại", self.controller.refresh_all)],
            ("id", "name", "category", "price", "stock", "unit", "status"),
            {
                "id": ("Mã", 80, "center"),
                "name": ("Tên sản phẩm", 260, "w"),
                "category": ("Danh mục", 180, "w"),
                "price": ("Giá", 120, "e"),
                "stock": ("Tồn kho", 100, "center"),
                "unit": ("ĐVT", 80, "center"),
                "status": ("Trạng thái", 100, "center"),
            },
        )
        self.product_tree = tree
        self.frames["products"] = frame

    def _build_categories(self):
        frame, tree = self._list_page(
            "Quản lý danh mục",
            [("Thêm", self._add_category_dialog), ("Sửa", self._edit_category_dialog), ("Xóa", self._delete_category), ("Tải lại", self.controller.refresh_all)],
            ("id", "name", "description"),
            {
                "id": ("Mã", 80, "center"),
                "name": ("Tên danh mục", 260, "w"),
                "description": ("Mô tả", 700, "w"),
            },
        )
        self.category_tree = tree
        self.frames["categories"] = frame

    def _build_customers(self):
        frame, tree = self._list_page(
            "Khách hàng",
            [("Thêm", self._add_customer_dialog), ("Sửa", self._edit_customer_dialog), ("Xóa", self._delete_customer), ("Tải lại", self.controller.refresh_all)],
            ("id", "name", "phone", "email", "address"),
            {
                "id": ("Mã", 80, "center"),
                "name": ("Tên", 220, "w"),
                "phone": ("SĐT", 140, "center"),
                "email": ("Email", 240, "w"),
                "address": ("Địa chỉ", 520, "w"),
            },
        )
        self.customer_tree = tree
        self.frames["customers"] = frame

    def _build_invoices(self):
        frame, tree = self._list_page(
            "Hóa đơn",
            [("Tải lại", self.controller.refresh_all)],
            ("id", "customer", "total_amount", "created_at"),
            {
                "id": ("Mã", 80, "center"),
                "customer": ("Khách hàng", 300, "w"),
                "total_amount": ("Tổng tiền", 160, "e"),
                "created_at": ("Thời gian", 240, "center"),
            },
        )
        self.invoice_tree = tree
        self.invoice_tree.bind("<Double-1>", self._view_invoice_detail)
        self.frames["invoices"] = frame

    def _build_users(self):
        frame, tree = self._list_page(
            "Quản lý nhân viên",
            [("Thêm", self._add_user_dialog), ("Sửa", self._edit_user_dialog), ("Xóa", self._delete_user), ("Tải lại", self.controller.refresh_all)],
            ("id", "username", "role", "created_at"),
            {
                "id": ("Mã", 80, "center"),
                "username": ("Tài khoản", 240, "w"),
                "role": ("Vai trò", 140, "center"),
                "created_at": ("Ngày tạo", 240, "center"),
            },
        )
        self.user_tree = tree
        self.frames["users"] = frame

    def _build_sales(self):
        frame = self._page_frame()
        ttk.Label(frame, text="Bán hàng nhanh", style="PageTitle.TLabel").pack(anchor="w")
        ttk.Label(frame, text="Tạo hóa đơn đơn giản, rõ ràng, có phần xem trước giá và tổng tiền.", style="Subtle.TLabel").pack(anchor="w", pady=(4, 12))

        content = ttk.Frame(frame, style="App.TFrame")
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=0)
        content.columnconfigure(1, weight=1)

        form_card = self._card(content, padding=18)
        form_card.grid(row=0, column=0, sticky="nw", padx=(0, 14))
        log_card = self._card(content, padding=12)
        log_card.grid(row=0, column=1, sticky="nsew")
        content.rowconfigure(0, weight=1)
        log_card.rowconfigure(0, weight=1)
        log_card.columnconfigure(0, weight=1)

        self.sale_customer_name = tk.StringVar()
        self.sale_product_name = tk.StringVar()
        self.sale_quantity = tk.StringVar(value="1")
        self.sale_price_var = tk.StringVar(value="0")
        self.sale_subtotal_var = tk.StringVar(value="0")
        self.sale_total_var = tk.StringVar(value="0")

        ttk.Label(form_card, text="Tên khách hàng", style="CardTitle.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 6))
        self.customer_combo = ttk.Combobox(form_card, textvariable=self.sale_customer_name, width=34, state="readonly")
        self.customer_combo.grid(row=1, column=0, pady=(0, 12), sticky="w")

        ttk.Label(form_card, text="Tên sản phẩm", style="CardTitle.TLabel").grid(row=2, column=0, sticky="w", pady=(0, 6))
        self.product_combo = ttk.Combobox(form_card, textvariable=self.sale_product_name, width=34, state="readonly")
        self.product_combo.grid(row=3, column=0, pady=(0, 12), sticky="w")
        self.product_combo.bind("<<ComboboxSelected>>", lambda e: self._update_sale_preview())

        ttk.Label(form_card, text="Số lượng", style="CardTitle.TLabel").grid(row=4, column=0, sticky="w", pady=(0, 6))
        qty_entry = ttk.Entry(form_card, textvariable=self.sale_quantity, width=36)
        qty_entry.grid(row=5, column=0, pady=(0, 12), sticky="w")
        qty_entry.bind("<KeyRelease>", lambda e: self._update_sale_preview())

        preview = ttk.LabelFrame(form_card, text="Tính tiền", padding=12)
        preview.grid(row=6, column=0, pady=(4, 12), sticky="ew")
        for i, (label, var) in enumerate([
            ("Đơn giá", self.sale_price_var),
            ("Thành tiền", self.sale_subtotal_var),
            ("Tổng tiền", self.sale_total_var),
        ]):
            ttk.Label(preview, text=label, style="Stats.TLabel").grid(row=i, column=0, sticky="w", pady=4)
            ttk.Label(preview, textvariable=var, style="CardTitle.TLabel").grid(row=i, column=1, sticky="e", pady=4)

        # chia 2 cột
        form_card.columnconfigure(0, weight=1)
        form_card.columnconfigure(1, weight=1)

        ttk.Button(form_card, text="Thêm sản phẩm", command=self._add_to_cart) \
            .grid(row=7, column=0, sticky="ew", padx=(0, 5), pady=10)

        ttk.Button(form_card, text="Tạo hóa đơn", style="Accent.TButton", command=self._create_invoice_multi) \
            .grid(row=7, column=1, sticky="ew", padx=(5, 0), pady=10)
        ttk.Label(form_card, text="Có thể chọn khách hàng để lưu hóa đơn hoặc để trống thành khách lẻ.", style="Stats.TLabel", wraplength=320, justify="left").grid(row=8, column=0, sticky="w", pady=(10, 0))

        columns = ("name", "qty", "price", "total")
        self.cart_table = ttk.Treeview(log_card, columns=columns, show="headings")

        self.cart_table.heading("name", text="Tên SP")
        self.cart_table.heading("qty", text="SL")
        self.cart_table.heading("price", text="Đơn giá")
        self.cart_table.heading("total", text="Thành tiền")

        self.cart_table.column("name", width=200)
        self.cart_table.column("qty", width=60, anchor="center")
        self.cart_table.column("price", width=100, anchor="e")
        self.cart_table.column("total", width=120, anchor="e")

        self.cart_table.grid(row=0, column=0, sticky="nsew")
        self.frames["sales"] = frame

    def _build_statusbar(self):
        self.status_var = tk.StringVar(value="Sẵn sàng")
        status = ttk.Frame(self.app_frame, style="Card.TFrame", padding=(14, 8))
        status.grid(row=1, column=0, columnspan=2, sticky="ew")
        ttk.Label(status, textvariable=self.status_var, style="Stats.TLabel").pack(anchor="w")

    def show_login(self):
        self.app_frame.grid_remove()
        self.login_frame.grid()
        self.login_username.set("")
        self.login_password.set("")

    def show_app(self, role):
        self.login_frame.grid_remove()
        self.app_frame.grid()
        self.role_label.config(text=f"Vai trò: {role}")
        is_admin = role == "Admin"
        for button in [self.btn_products, self.btn_categories, self.btn_customers, self.btn_invoices, self.btn_users]:
            button.config(state="normal" if is_admin else "disabled")
        self.btn_sales.config(state="normal")
        self.btn_refresh.config(state="normal")
        self.btn_seed_customers.config(state="normal" if is_admin else "disabled")
        self.btn_logout.config(state="normal")
        self.show_frame("dashboard")

    def show_frame(self, page_name):
        for frame in self.frames.values():
            frame.grid_remove()
        self.frames[page_name].grid(row=0, column=0, sticky="nsew")

    def _do_login(self):
        user = self.controller.login(self.login_username.get().strip(), self.login_password.get())
        if not user:
            self.show_error("Đăng nhập thất bại", "Sai tên đăng nhập hoặc mật khẩu")
            return
        self.show_app(user["role"])
        self.controller.refresh_all()

    def _selected_id(self, tree):
        item = tree.focus()
        if not item:
            return None
        values = tree.item(item, "values")
        return values[0] if values else None

    def _add_product_dialog(self):
        self._open_product_dialog("Thêm sản phẩm")

    def _edit_product_dialog(self):
        self._open_product_dialog("Sửa sản phẩm", self._selected_id(self.product_tree))

    def _open_product_dialog(self, title, product_id=None):
        if not product_id and title.startswith("Sửa"):
            self.show_error("Thông báo", "Vui lòng chọn sản phẩm cần sửa.")
            return
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.configure(bg=self.colors["bg"])
        dialog.grab_set()
        dialog.resizable(False, False)
        card = self._card(dialog, padding=18)
        card.pack(padx=16, pady=16)
        values = {"Tên": "", "Danh mục": "", "Giá": "0", "Tồn kho": "0", "Đơn vị": "cái", "Trạng thái": "active"}
        if product_id:
            selected = self.product_tree.item(self.product_tree.focus(), "values")
            values.update({"Tên": selected[1], "Danh mục": selected[2], "Giá": selected[3].replace(",", ""), "Tồn kho": selected[4], "Đơn vị": selected[5], "Trạng thái": selected[6]})
        fields = {}
        for i, (label, default) in enumerate(values.items()):
            ttk.Label(card, text=label, style="CardTitle.TLabel").grid(row=i, column=0, sticky="w", padx=(0, 12), pady=6)
            var = tk.StringVar(value=default)
            if label == "Danh mục":
                combo = ttk.Combobox(card, textvariable=var, width=28, state="readonly")
                combo['values'] = [name for _, name in self.category_options]
                combo.grid(row=i, column=1, sticky="ew", pady=6)
            else:
                ttk.Entry(card, textvariable=var, width=30).grid(row=i, column=1, sticky="ew", pady=6)
            fields[label] = var
        def save():
            try:
                name = fields["Tên"].get().strip()
                category_name = fields["Danh mục"].get().strip()
                category_id = self.category_name_to_id.get(category_name)
                price = float(fields["Giá"].get())
                stock = int(fields["Tồn kho"].get())
                unit = fields["Đơn vị"].get().strip() or "cái"
                status = fields["Trạng thái"].get().strip() or "active"
                if product_id:
                    self.controller.update_product(product_id, name, category_id, price, stock, unit, status)
                else:
                    self.controller.add_product(name, category_id, price, stock, unit, status)
                dialog.destroy()
            except Exception as exc:
                self.show_error("Lỗi", str(exc))
        ttk.Button(card, text="Lưu", style="Accent.TButton", command=save).grid(row=len(values), column=0, columnspan=2, pady=(14, 0), sticky="ew")

    def _delete_product(self):
        product_id = self._selected_id(self.product_tree)
        if not product_id:
            self.show_error("Thông báo", "Vui lòng chọn sản phẩm cần xóa.")
            return
        if messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa sản phẩm này?"):
            self.controller.delete_product(product_id)

    def _add_category_dialog(self):
        self._open_category_dialog("Thêm danh mục")

    def _edit_category_dialog(self):
        self._open_category_dialog("Sửa danh mục", self._selected_id(self.category_tree))

    def _open_category_dialog(self, title, category_id=None):
        if not category_id and title.startswith("Sửa"):
            self.show_error("Thông báo", "Vui lòng chọn danh mục cần sửa.")
            return
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.configure(bg=self.colors["bg"])
        dialog.grab_set()
        dialog.resizable(False, False)
        card = self._card(dialog, padding=18)
        card.pack(padx=16, pady=16)
        ttk.Label(card, text="Tên", style="CardTitle.TLabel").grid(row=0, column=0, sticky="w", padx=(0, 12), pady=6)
        name_var = tk.StringVar()
        ttk.Entry(card, textvariable=name_var, width=35).grid(row=0, column=1, sticky="ew", pady=6)
        ttk.Label(card, text="Mô tả", style="CardTitle.TLabel").grid(row=1, column=0, sticky="w", padx=(0, 12), pady=6)
        desc_var = tk.StringVar()
        ttk.Entry(card, textvariable=desc_var, width=35).grid(row=1, column=1, sticky="ew", pady=6)
        if category_id:
            current = self.category_tree.item(self.category_tree.focus(), "values")
            name_var.set(current[1])
            desc_var.set(current[2])
        def save():
            try:
                if category_id:
                    self.controller.update_category(category_id, name_var.get().strip(), desc_var.get().strip())
                else:
                    self.controller.add_category(name_var.get().strip(), desc_var.get().strip())
                dialog.destroy()
            except Exception as exc:
                self.show_error("Lỗi", str(exc))
        ttk.Button(card, text="Lưu", style="Accent.TButton", command=save).grid(row=2, column=0, columnspan=2, pady=(14, 0), sticky="ew")

    def _delete_category(self):
        category_id = self._selected_id(self.category_tree)
        if not category_id:
            self.show_error("Thông báo", "Vui lòng chọn danh mục cần xóa.")
            return
        if messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa danh mục này?"):
            self.controller.delete_category(category_id)

    def _add_customer_dialog(self):
        self._open_customer_dialog("Thêm khách hàng")

    def _edit_customer_dialog(self):
        self._open_customer_dialog("Sửa khách hàng", self._selected_id(self.customer_tree))

    def _open_customer_dialog(self, title, customer_id=None):
        if not customer_id and title.startswith("Sửa"):
            self.show_error("Thông báo", "Vui lòng chọn khách hàng cần sửa.")
            return
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.configure(bg=self.colors["bg"])
        dialog.grab_set()
        dialog.resizable(False, False)
        card = self._card(dialog, padding=18)
        card.pack(padx=16, pady=16)
        labels = ["Tên", "SĐT", "Email", "Địa chỉ"]
        vars_map = {label: tk.StringVar() for label in labels}
        if customer_id:
            current = self.customer_tree.item(self.customer_tree.focus(), "values")
            vars_map["Tên"].set(current[1])
            vars_map["SĐT"].set(current[2])
            vars_map["Email"].set(current[3])
            vars_map["Địa chỉ"].set(current[4])
        for i, label in enumerate(labels):
            ttk.Label(card, text=label, style="CardTitle.TLabel").grid(row=i, column=0, sticky="w", padx=(0, 12), pady=6)
            ttk.Entry(card, textvariable=vars_map[label], width=35).grid(row=i, column=1, sticky="ew", pady=6)
        def save():
            try:
                if customer_id:
                    self.controller.update_customer(customer_id, vars_map["Tên"].get().strip(), vars_map["SĐT"].get().strip(), vars_map["Email"].get().strip(), vars_map["Địa chỉ"].get().strip())
                else:
                    self.controller.add_customer(vars_map["Tên"].get().strip(), vars_map["SĐT"].get().strip(), vars_map["Email"].get().strip(), vars_map["Địa chỉ"].get().strip())
                dialog.destroy()
            except Exception as exc:
                self.show_error("Lỗi", str(exc))
        ttk.Button(card, text="Lưu", style="Accent.TButton", command=save).grid(row=len(labels), column=0, columnspan=2, pady=(14, 0), sticky="ew")

    def _delete_customer(self):
        customer_id = self._selected_id(self.customer_tree)
        if not customer_id:
            self.show_error("Thông báo", "Vui lòng chọn khách hàng cần xóa.")
            return
        if messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa khách hàng này?"):
            self.controller.delete_customer(customer_id)

    def _add_user_dialog(self):
        self._open_user_dialog("Thêm nhân viên")

    def _edit_user_dialog(self):
        self._open_user_dialog("Sửa nhân viên", self._selected_id(self.user_tree))

    def _open_user_dialog(self, title, user_id=None):
        if not user_id and title.startswith("Sửa"):
            self.show_error("Thông báo", "Vui lòng chọn nhân viên cần sửa.")
            return
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.configure(bg=self.colors["bg"])
        dialog.grab_set()
        dialog.resizable(False, False)
        card = self._card(dialog, padding=18)
        card.pack(padx=16, pady=16)
        username_var = tk.StringVar()
        password_var = tk.StringVar()
        role_var = tk.StringVar(value="Staff")
        if user_id:
            current = self.user_tree.item(self.user_tree.focus(), "values")
            username_var.set(current[1])
            role_var.set(current[2])
        fields = [
            ("Tài khoản", ttk.Entry(card, textvariable=username_var, width=35)),
            ("Mật khẩu", ttk.Entry(card, textvariable=password_var, width=35, show="*")),
            ("Vai trò", ttk.Combobox(card, textvariable=role_var, values=["Admin", "Staff"], state="readonly", width=32)),
        ]
        for i, (label, widget) in enumerate(fields):
            ttk.Label(card, text=label, style="CardTitle.TLabel").grid(row=i, column=0, sticky="w", padx=(0, 12), pady=6)
            widget.grid(row=i, column=1, sticky="ew", pady=6)
        def save():
            try:
                if user_id:
                    self.controller.update_user(user_id, username_var.get().strip(), password_var.get().strip() or None, role_var.get())
                else:
                    self.controller.add_user(username_var.get().strip(), password_var.get().strip(), role_var.get())
                dialog.destroy()
            except Exception as exc:
                self.show_error("Lỗi", str(exc))
        ttk.Button(card, text="Lưu", style="Accent.TButton", command=save).grid(row=3, column=0, columnspan=2, pady=(14, 0), sticky="ew")

    def _delete_user(self):
        user_id = self._selected_id(self.user_tree)
        if not user_id:
            self.show_error("Thông báo", "Vui lòng chọn nhân viên cần xóa.")
            return
        if messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa nhân viên này?"):
            self.controller.delete_user(user_id)

    def update_dashboard(self, summary):
        self.dashboard_summary.config(
            text=(
                f"Sản phẩm: {summary['products']} | Danh mục: {summary['categories']} | Khách hàng: {summary['customers']} | "
                f"Hóa đơn: {summary['invoices']} | Nhân viên: {summary['users']} | Doanh thu: {summary['revenue']:,.0f} | "
                f"Tồn kho thấp: {summary['low_stock']}"
            )
        )
        self.stat_cards["products"].config(text=str(summary["products"]))
        self.stat_cards["categories"].config(text=str(summary["categories"]))
        self.stat_cards["invoices"].config(text=str(summary["invoices"]))
        self.stat_cards["revenue"].config(text=f"{summary['revenue']:,.0f}")
        self._draw_revenue_chart(summary.get("revenue_daily", []))
        self._draw_top_products_chart(summary.get("top_products", []))
        self.status_var.set("Dữ liệu đã được tải.")

    def _draw_revenue_chart(self, revenue_rows):
        for child in self.revenue_chart_frame.winfo_children():
            child.destroy()
        fig = Figure(figsize=(6, 3.7), dpi=100, facecolor="#FFFFFF")
        ax = fig.add_subplot(111)
        labels = [row.get("period") for row in revenue_rows][-10:]
        values = [float(row.get("total_revenue", 0) or 0) for row in revenue_rows][-10:]
        if labels:
            ax.plot(labels, values, marker="o", linewidth=2.5, color=self.colors["primary"])
            ax.fill_between(labels, values, color=self.colors["primary"], alpha=0.12)
            ax.set_title("Doanh thu gần đây", fontsize=12, fontweight="bold")
            ax.set_xlabel("Ngày")
            ax.set_ylabel("VNĐ")
            ax.grid(alpha=0.2)
            ax.tick_params(axis="x", rotation=45)
        else:
            ax.text(0.5, 0.5, "Chưa có dữ liệu doanh thu", ha="center", va="center")
            ax.axis("off")
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.revenue_chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def _draw_top_products_chart(self, top_products):
        for child in self.top_products_chart_frame.winfo_children():
            child.destroy()
        fig = Figure(figsize=(6, 3.7), dpi=100, facecolor="#FFFFFF")
        ax = fig.add_subplot(111)
        labels = [row.get("name") for row in top_products][::-1]
        values = [int(row.get("total_sold", 0) or 0) for row in top_products][::-1]
        if labels:
            ax.barh(labels, values, color=self.colors["success"])
            ax.set_title("Top sản phẩm bán chạy", fontsize=12, fontweight="bold")
            ax.set_xlabel("Số lượng bán")
            ax.grid(axis="x", alpha=0.2)
        else:
            ax.text(0.5, 0.5, "Chưa có dữ liệu bán hàng", ha="center", va="center")
            ax.axis("off")
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.top_products_chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def update_products(self, products):
        self.product_options = []
        self.product_name_to_data = {}
        for item in self.product_tree.get_children():
            self.product_tree.delete(item)
        names = []
        for idx, product in enumerate(products):
            name = product.get("name", "")
            self.product_options.append(name)
            self.product_name_to_data[name] = product
            names.append(name)
            self.product_tree.insert(
                "",
                "end",
                tags=("even" if idx % 2 == 0 else "odd",),
                values=(
                    product.get("id", ""),
                    name,
                    product.get("category_name") or "Chưa gán",
                    f"{float(product.get('price', 0)):,.0f}",
                    product.get("stock_quantity", 0),
                    product.get("unit", "cái"),
                    product.get("status", "active"),
                ),
            )
        self.product_combo['values'] = names
        self._apply_tree_hover(self.product_tree)

    def update_categories(self, categories):
        self.category_options = []
        self.category_name_to_id = {}
        for item in self.category_tree.get_children():
            self.category_tree.delete(item)
        for idx, category in enumerate(categories):
            cid = category.get("id", "")
            name = category.get("name", "")
            self.category_options.append((cid, name))
            self.category_name_to_id[name] = cid
            self.category_tree.insert("", "end", tags=("even" if idx % 2 == 0 else "odd",), values=(cid, name, category.get("description", "")))
        self._apply_tree_hover(self.category_tree)

    def update_customers(self, customers):
        self.customer_options = []
        self.customer_name_to_id = {}
        for item in self.customer_tree.get_children():
            self.customer_tree.delete(item)
        names = []
        for idx, customer in enumerate(customers):
            name = customer.get("name", "")
            self.customer_options.append(name)
            self.customer_name_to_id[name] = customer.get("id")
            names.append(name)
            self.customer_tree.insert(
                "",
                "end",
                tags=("even" if idx % 2 == 0 else "odd",),
                values=(customer.get("id", ""), name, customer.get("phone", ""), customer.get("email", ""), customer.get("address", "")),
            )
        self.customer_combo['values'] = names
        self._apply_tree_hover(self.customer_tree)

    def update_users(self, users):
        for item in self.user_tree.get_children():
            self.user_tree.delete(item)
        for idx, user in enumerate(users):
            self.user_tree.insert("", "end", tags=("even" if idx % 2 == 0 else "odd",), values=(user.get("id", ""), user.get("username", ""), user.get("role", ""), user.get("created_at", "")))
        self._apply_tree_hover(self.user_tree)

    def update_invoices(self, invoices):
        for item in self.invoice_tree.get_children():
            self.invoice_tree.delete(item)
        for idx, invoice in enumerate(invoices):
            self.invoice_tree.insert("", "end", tags=("even" if idx % 2 == 0 else "odd",), values=(invoice.get("id", ""), invoice.get("customer_name") or "Khách lẻ", f"{float(invoice.get('total_amount', 0)):,.0f}", invoice.get("created_at", "")))
        self._apply_tree_hover(self.invoice_tree)

    def _apply_tree_hover(self, tree):
        tree.unbind("<Motion>")
        tree.unbind("<Leave>")

        def on_motion(event):
            row = tree.identify_row(event.y)
            for item in tree.get_children():
                tags = list(tree.item(item, "tags"))
                tags = [t for t in tags if t != "hover"]
                tree.item(item, tags=tags)
            if row:
                tags = list(tree.item(row, "tags"))
                if "hover" not in tags:
                    tags.append("hover")
                tree.item(row, tags=tags)

        def on_leave(event):
            for item in tree.get_children():
                tags = list(tree.item(item, "tags"))
                tags = [t for t in tags if t != "hover"]
                tree.item(item, tags=tags)

        tree.bind("<Motion>", on_motion)
        tree.bind("<Leave>", on_leave)

    def _update_sale_preview(self):
        try:
            product = self.product_name_to_data.get(self.sale_product_name.get())
            if not product:
                self.sale_price_var.set("0")
                self.sale_subtotal_var.set("0")
                self.sale_total_var.set("0")
                return
            quantity = int(self.sale_quantity.get()) if self.sale_quantity.get().strip() else 0
            price = float(product.get("price", 0))
            subtotal = price * quantity
            self.sale_price_var.set(f"{price:,.0f}")
            self.sale_subtotal_var.set(f"{subtotal:,.0f}")
            self.sale_total_var.set(f"{subtotal:,.0f}")
        except Exception:
            self.sale_price_var.set("0")
            self.sale_subtotal_var.set("0")
            self.sale_total_var.set("0")

    def _create_quick_invoice(self):
        try:
            customer_name = self.sale_customer_name.get().strip()
            product_name = self.sale_product_name.get().strip()
            quantity = int(self.sale_quantity.get())
            if quantity <= 0:
                raise ValueError("Số lượng phải lớn hơn 0")
            customer_id = self.customer_name_to_id.get(customer_name)
            if customer_name and customer_id is None:
                raise ValueError("Không tìm thấy khách hàng")
            product = self.product_name_to_data.get(product_name)
            if not product:
                raise ValueError("Không tìm thấy sản phẩm")
            price = float(product.get("price", 0))
            invoice_id = self.controller.create_invoice(customer_id, [{"product_id": int(product["id"]), "quantity": quantity, "unit_price": price}])
            self.sale_log.insert("end", f"Đã tạo hóa đơn #{invoice_id} - {product_name} x {quantity} = {price * quantity:,.0f}\n")
            self.controller.refresh_all()
        except Exception as exc:
            self.show_error("Lỗi bán hàng", str(exc))

    def show_error(self, title, message):
        messagebox.showerror(title, message)

    def show_info(self, title, message):
        messagebox.showinfo(title, message)

    def _add_to_cart(self):
        try:
            name = self.sale_product_name.get()
            qty = int(self.sale_quantity.get())

            if qty <= 0:
                raise ValueError("Số lượng phải > 0")

            product = self.product_name_to_data.get(name)
            if not product:
                raise ValueError("Chưa chọn sản phẩm")

            price = float(product["price"])
            total = price * qty

            self.cart_table.insert("", "end", values=(name, qty, f"{price:,.0f}", f"{total:,.0f}"))
            self._update_total()

        except Exception as e:
            self.show_error("Lỗi", str(e))

    def _update_total(self):
        total = 0
        for item in self.cart_table.get_children():
            val = self.cart_table.item(item, "values")[3]
            total += float(val.replace(",", ""))

        self.sale_total_var.set(f"{total:,.0f}")

    def _create_invoice_multi(self):
        try:
            customer_name = self.sale_customer_name.get().strip()
            customer_id = self.customer_name_to_id.get(customer_name)

            items = []

            for row in self.cart_table.get_children():
                values = self.cart_table.item(row, "values")
                name = values[0]
                qty = int(values[1])

                product = self.product_name_to_data.get(name)
                if not product:
                    continue

                items.append({
                    "product_id": int(product["id"]),
                    "quantity": qty,
                    "unit_price": float(product["price"])
                })

            if not items:
                raise ValueError("Chưa có sản phẩm")

            invoice_id = self.controller.create_invoice(customer_id, items)

            self.show_info("OK", f"Đã tạo hóa đơn #{invoice_id}")

            for row in self.cart_table.get_children():
                self.cart_table.delete(row)

            self.sale_total_var.set("0")
            self.controller.refresh_all()

        except Exception as e:
            self.show_error("Lỗi", str(e))

    def _view_invoice_detail(self, event):
        try:
            selected = self.invoice_tree.focus()
            if not selected:
                return

            invoice_id = self.invoice_tree.item(selected, "values")[0]

            details = self.controller.get_invoice_detail(invoice_id)

            dialog = tk.Toplevel(self)
            dialog.title(f"Hóa đơn #{invoice_id}")
            dialog.geometry("500x400")

            tree = ttk.Treeview(dialog, columns=("name", "qty", "price", "total"), show="headings")
            tree.heading("name", text="Sản phẩm")
            tree.heading("qty", text="SL")
            tree.heading("price", text="Đơn giá")
            tree.heading("total", text="Thành tiền")

            tree.pack(fill="both", expand=True)

            for item in details:
                total = item["quantity"] * item["unit_price"]
                tree.insert("", "end", values=(
                    item["product_name"],
                    item["quantity"],
                    f"{item['unit_price']:,.0f}",
                    f"{total:,.0f}"
                ))

        except Exception as e:
            self.show_error("Lỗi", str(e))
    def run(self):
        self.mainloop()
