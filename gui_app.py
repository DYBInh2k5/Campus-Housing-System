"""
Desktop GUI Application cho Hệ thống Tìm kiếm Nhà ở Sinh viên
Sử dụng tkinter với thiết kế hiện đại và đẹp mắt
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import tkinter.font as tkFont
from PIL import Image, ImageTk
import threading
import time
from datetime import datetime

from models.apartment import Apartment
from models.student import Student
from models.owner import Owner
from services.apartment_service import ApartmentService
from services.search_service import SearchService

class ModernStyle:
    """Định nghĩa style hiện đại cho ứng dụng"""
    
    # Màu sắc chính
    PRIMARY_COLOR = "#2E86AB"      # Xanh dương chính
    SECONDARY_COLOR = "#A23B72"    # Tím hồng
    ACCENT_COLOR = "#F18F01"       # Cam
    SUCCESS_COLOR = "#C73E1D"      # Đỏ cam
    
    # Màu nền
    BG_COLOR = "#F5F7FA"          # Xám nhạt
    CARD_BG = "#FFFFFF"           # Trắng
    SIDEBAR_BG = "#2C3E50"        # Xám đậm
    
    # Màu chữ
    TEXT_PRIMARY = "#2C3E50"      # Xám đậm
    TEXT_SECONDARY = "#7F8C8D"    # Xám nhạt
    TEXT_WHITE = "#FFFFFF"        # Trắng
    
    # Font
    FONT_FAMILY = "Segoe UI"
    FONT_SIZE_LARGE = 16
    FONT_SIZE_MEDIUM = 12
    FONT_SIZE_SMALL = 10

class CampusHousingGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.setup_services()
        self.setup_styles()
        self.create_widgets()
        # Khởi tạo dữ liệu sau khi tạo xong widgets
        self.root.after(100, self.initialize_data)
    
    def setup_window(self):
        """Thiết lập cửa sổ chính"""
        self.root.title("🏠 Campus Housing System - Hệ thống Tìm kiếm Nhà ở Sinh viên")
        self.root.geometry("1400x900")
        self.root.configure(bg=ModernStyle.BG_COLOR)
        
        # Icon cho ứng dụng (nếu có)
        try:
            self.root.iconbitmap("icon.ico")
        except:
            pass
        
        # Không cho phép resize quá nhỏ
        self.root.minsize(1200, 800)
    
    def setup_services(self):
        """Khởi tạo các service"""
        self.apartment_service = ApartmentService()
        self.search_service = SearchService()
    
    def setup_styles(self):
        """Thiết lập style cho ttk widgets"""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Style cho buttons
        self.style.configure('Primary.TButton',
                           background=ModernStyle.PRIMARY_COLOR,
                           foreground=ModernStyle.TEXT_WHITE,
                           font=(ModernStyle.FONT_FAMILY, ModernStyle.FONT_SIZE_MEDIUM, 'bold'),
                           padding=(20, 10))
        
        self.style.configure('Secondary.TButton',
                           background=ModernStyle.SECONDARY_COLOR,
                           foreground=ModernStyle.TEXT_WHITE,
                           font=(ModernStyle.FONT_FAMILY, ModernStyle.FONT_SIZE_MEDIUM),
                           padding=(15, 8))
        
        # Style cho labels
        self.style.configure('Title.TLabel',
                           background=ModernStyle.BG_COLOR,
                           foreground=ModernStyle.TEXT_PRIMARY,
                           font=(ModernStyle.FONT_FAMILY, ModernStyle.FONT_SIZE_LARGE, 'bold'))
        
        self.style.configure('Subtitle.TLabel',
                           background=ModernStyle.BG_COLOR,
                           foreground=ModernStyle.TEXT_SECONDARY,
                           font=(ModernStyle.FONT_FAMILY, ModernStyle.FONT_SIZE_MEDIUM))
    
    def create_widgets(self):
        """Tạo các widget chính"""
        # Main container
        self.main_frame = tk.Frame(self.root, bg=ModernStyle.BG_COLOR)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Sidebar
        self.create_sidebar()
        
        # Content area
        self.create_content_area()
        
        # Status bar
        self.create_status_bar()
    
    def create_sidebar(self):
        """Tạo sidebar navigation"""
        self.sidebar = tk.Frame(self.main_frame, bg=ModernStyle.SIDEBAR_BG, width=250)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.sidebar.pack_propagate(False)
        
        # Logo/Title
        title_frame = tk.Frame(self.sidebar, bg=ModernStyle.SIDEBAR_BG)
        title_frame.pack(fill=tk.X, pady=20)
        
        title_label = tk.Label(title_frame, 
                              text="🏠 Campus Housing",
                              bg=ModernStyle.SIDEBAR_BG,
                              fg=ModernStyle.TEXT_WHITE,
                              font=(ModernStyle.FONT_FAMILY, 18, 'bold'))
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame,
                                 text="Hệ thống Tìm kiếm Nhà ở",
                                 bg=ModernStyle.SIDEBAR_BG,
                                 fg=ModernStyle.TEXT_SECONDARY,
                                 font=(ModernStyle.FONT_FAMILY, 10))
        subtitle_label.pack()
        
        # Navigation buttons
        nav_buttons = [
            ("🏠 Trang chủ", self.show_home),
            ("🔍 Tìm kiếm", self.show_search),
            ("📋 Danh sách căn hộ", self.show_apartments),
            ("👤 Quản lý chủ nhà", self.show_owner_management),
            ("📊 Thống kê", self.show_statistics),
            ("ℹ️ Giới thiệu", self.show_about)
        ]
        
        self.nav_buttons = {}
        for text, command in nav_buttons:
            btn = tk.Button(self.sidebar,
                           text=text,
                           command=command,
                           bg=ModernStyle.SIDEBAR_BG,
                           fg=ModernStyle.TEXT_WHITE,
                           font=(ModernStyle.FONT_FAMILY, 12),
                           bd=0,
                           pady=15,
                           anchor='w',
                           padx=20)
            btn.pack(fill=tk.X, pady=2)
            
            # Hover effects
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=ModernStyle.PRIMARY_COLOR))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=ModernStyle.SIDEBAR_BG))
            
            self.nav_buttons[text] = btn 
   
    def create_content_area(self):
        """Tạo khu vực nội dung chính"""
        self.content_frame = tk.Frame(self.main_frame, bg=ModernStyle.BG_COLOR)
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Header
        self.header_frame = tk.Frame(self.content_frame, bg=ModernStyle.CARD_BG, height=80)
        self.header_frame.pack(fill=tk.X, pady=(0, 10))
        self.header_frame.pack_propagate(False)
        
        # Welcome message
        welcome_label = tk.Label(self.header_frame,
                               text="Chào mừng đến với Campus Housing System",
                               bg=ModernStyle.CARD_BG,
                               fg=ModernStyle.TEXT_PRIMARY,
                               font=(ModernStyle.FONT_FAMILY, 20, 'bold'))
        welcome_label.pack(pady=20)
        
        # Main content area (will be replaced by different pages)
        self.main_content = tk.Frame(self.content_frame, bg=ModernStyle.BG_COLOR)
        self.main_content.pack(fill=tk.BOTH, expand=True)
        
        # Show home page by default
        self.show_home()
    
    def create_status_bar(self):
        """Tạo thanh trạng thái"""
        self.status_bar = tk.Frame(self.root, bg=ModernStyle.SIDEBAR_BG, height=30)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_label = tk.Label(self.status_bar,
                                   text="Sẵn sàng",
                                   bg=ModernStyle.SIDEBAR_BG,
                                   fg=ModernStyle.TEXT_WHITE,
                                   font=(ModernStyle.FONT_FAMILY, 9))
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Time label
        self.time_label = tk.Label(self.status_bar,
                                 text="",
                                 bg=ModernStyle.SIDEBAR_BG,
                                 fg=ModernStyle.TEXT_WHITE,
                                 font=(ModernStyle.FONT_FAMILY, 9))
        self.time_label.pack(side=tk.RIGHT, padx=10, pady=5)
        
        self.update_time()
    
    def update_time(self):
        """Cập nhật thời gian"""
        current_time = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)
    
    def clear_content(self):
        """Xóa nội dung hiện tại"""
        for widget in self.main_content.winfo_children():
            widget.destroy()
    
    def update_status(self, message):
        """Cập nhật thanh trạng thái"""
        if hasattr(self, 'status_label') and self.status_label:
            self.status_label.config(text=message)
            self.root.update()
    
    def show_home(self):
        """Hiển thị trang chủ"""
        self.clear_content()
        self.update_status("Đang tải trang chủ...")
        
        # Statistics cards
        stats_frame = tk.Frame(self.main_content, bg=ModernStyle.BG_COLOR)
        stats_frame.pack(fill=tk.X, pady=20)
        
        apartments = Apartment.get_all_apartments()
        available_apartments = Apartment.get_available_apartments()
        owners = self.apartment_service.get_all_owners()
        
        stats = [
            ("Tổng căn hộ", len(apartments), "🏠", ModernStyle.PRIMARY_COLOR),
            ("Còn trống", len(available_apartments), "✅", ModernStyle.SUCCESS_COLOR),
            ("Đã cho thuê", len(apartments) - len(available_apartments), "❌", ModernStyle.SECONDARY_COLOR),
            ("Chủ nhà", len(owners), "👤", ModernStyle.ACCENT_COLOR)
        ]
        
        for i, (title, value, icon, color) in enumerate(stats):
            card = self.create_stat_card(stats_frame, title, value, icon, color)
            card.grid(row=0, column=i, padx=10, sticky="ew")
        
        stats_frame.grid_columnconfigure(0, weight=1)
        stats_frame.grid_columnconfigure(1, weight=1)
        stats_frame.grid_columnconfigure(2, weight=1)
        stats_frame.grid_columnconfigure(3, weight=1)
        
        # Recent apartments
        recent_frame = tk.LabelFrame(self.main_content,
                                   text="🏠 Căn hộ mới nhất",
                                   bg=ModernStyle.BG_COLOR,
                                   fg=ModernStyle.TEXT_PRIMARY,
                                   font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        recent_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Treeview for apartments
        columns = ("ID", "Vị trí", "Phòng", "Giá thuê", "Chủ nhà", "Trạng thái")
        self.home_tree = ttk.Treeview(recent_frame, columns=columns, show="headings", height=10)
        
        for col in columns:
            self.home_tree.heading(col, text=col)
            self.home_tree.column(col, width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(recent_frame, orient=tk.VERTICAL, command=self.home_tree.yview)
        self.home_tree.configure(yscrollcommand=scrollbar.set)
        
        self.home_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        
        # Load data
        self.load_apartments_to_tree(self.home_tree, available_apartments[:10])
        
        self.update_status("Trang chủ đã tải xong")
    
    def create_stat_card(self, parent, title, value, icon, color):
        """Tạo thẻ thống kê"""
        card = tk.Frame(parent, bg=ModernStyle.CARD_BG, relief=tk.RAISED, bd=1)
        
        # Icon
        icon_label = tk.Label(card,
                            text=icon,
                            bg=ModernStyle.CARD_BG,
                            fg=color,
                            font=(ModernStyle.FONT_FAMILY, 24))
        icon_label.pack(pady=(10, 5))
        
        # Value
        value_label = tk.Label(card,
                             text=str(value),
                             bg=ModernStyle.CARD_BG,
                             fg=ModernStyle.TEXT_PRIMARY,
                             font=(ModernStyle.FONT_FAMILY, 20, 'bold'))
        value_label.pack()
        
        # Title
        title_label = tk.Label(card,
                             text=title,
                             bg=ModernStyle.CARD_BG,
                             fg=ModernStyle.TEXT_SECONDARY,
                             font=(ModernStyle.FONT_FAMILY, 10))
        title_label.pack(pady=(0, 10))
        
        return card   
 
    def show_search(self):
        """Hiển thị trang tìm kiếm"""
        self.clear_content()
        self.update_status("Đang tải trang tìm kiếm...")
        
        # Search form
        search_frame = tk.LabelFrame(self.main_content,
                                   text="🔍 Tìm kiếm căn hộ",
                                   bg=ModernStyle.BG_COLOR,
                                   fg=ModernStyle.TEXT_PRIMARY,
                                   font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        search_frame.pack(fill=tk.X, pady=10, padx=10)
        
        # Form fields
        form_frame = tk.Frame(search_frame, bg=ModernStyle.BG_COLOR)
        form_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Max rent
        tk.Label(form_frame, text="Giá thuê tối đa (VND):",
                bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                font=(ModernStyle.FONT_FAMILY, 11)).grid(row=0, column=0, sticky="w", pady=5)
        
        self.max_rent_var = tk.StringVar()
        max_rent_entry = tk.Entry(form_frame, textvariable=self.max_rent_var,
                                font=(ModernStyle.FONT_FAMILY, 11), width=20)
        max_rent_entry.grid(row=0, column=1, padx=10, pady=5, sticky="w")
        
        # Min bedrooms
        tk.Label(form_frame, text="Số phòng ngủ tối thiểu:",
                bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                font=(ModernStyle.FONT_FAMILY, 11)).grid(row=0, column=2, sticky="w", pady=5, padx=(20, 0))
        
        self.min_bedrooms_var = tk.StringVar()
        bedrooms_combo = ttk.Combobox(form_frame, textvariable=self.min_bedrooms_var,
                                    values=["", "1", "2", "3", "4+"], width=10)
        bedrooms_combo.grid(row=0, column=3, padx=10, pady=5, sticky="w")
        
        # Location
        tk.Label(form_frame, text="Vị trí:",
                bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                font=(ModernStyle.FONT_FAMILY, 11)).grid(row=1, column=0, sticky="w", pady=5)
        
        self.location_var = tk.StringVar()
        location_entry = tk.Entry(form_frame, textvariable=self.location_var,
                                font=(ModernStyle.FONT_FAMILY, 11), width=30)
        location_entry.grid(row=1, column=1, columnspan=2, padx=10, pady=5, sticky="w")
        
        # Search button
        search_btn = tk.Button(form_frame,
                             text="🔍 Tìm kiếm",
                             command=self.perform_search,
                             bg=ModernStyle.PRIMARY_COLOR,
                             fg=ModernStyle.TEXT_WHITE,
                             font=(ModernStyle.FONT_FAMILY, 11, 'bold'),
                             padx=20, pady=8)
        search_btn.grid(row=1, column=3, padx=10, pady=5)
        
        # Quick search buttons
        quick_frame = tk.Frame(search_frame, bg=ModernStyle.BG_COLOR)
        quick_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        tk.Label(quick_frame, text="Tìm kiếm nhanh:",
                bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                font=(ModernStyle.FONT_FAMILY, 11, 'bold')).pack(anchor="w")
        
        quick_buttons_frame = tk.Frame(quick_frame, bg=ModernStyle.BG_COLOR)
        quick_buttons_frame.pack(fill=tk.X, pady=5)
        
        quick_buttons = [
            ("🔥 Rẻ nhất", self.search_cheapest),
            ("💎 Đắt nhất", self.search_most_expensive),
            ("🏠 1 phòng", lambda: self.quick_search_bedrooms(1)),
            ("🏠 2 phòng", lambda: self.quick_search_bedrooms(2)),
            ("📍 Quận 1", lambda: self.quick_search_location("Quận 1"))
        ]
        
        for text, command in quick_buttons:
            btn = tk.Button(quick_buttons_frame,
                          text=text,
                          command=command,
                          bg=ModernStyle.SECONDARY_COLOR,
                          fg=ModernStyle.TEXT_WHITE,
                          font=(ModernStyle.FONT_FAMILY, 10),
                          padx=15, pady=5)
            btn.pack(side=tk.LEFT, padx=5)
        
        # Results area
        results_frame = tk.LabelFrame(self.main_content,
                                    text="📋 Kết quả tìm kiếm",
                                    bg=ModernStyle.BG_COLOR,
                                    fg=ModernStyle.TEXT_PRIMARY,
                                    font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        results_frame.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)
        
        # Results treeview
        columns = ("ID", "Vị trí", "Phòng", "Giá thuê", "Chủ nhà", "Trạng thái")
        self.search_tree = ttk.Treeview(results_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.search_tree.heading(col, text=col)
            self.search_tree.column(col, width=150)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.search_tree.yview)
        h_scrollbar = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL, command=self.search_tree.xview)
        self.search_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        self.search_tree.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        v_scrollbar.grid(row=0, column=1, sticky="ns", pady=10)
        h_scrollbar.grid(row=1, column=0, sticky="ew", padx=10)
        
        results_frame.grid_rowconfigure(0, weight=1)
        results_frame.grid_columnconfigure(0, weight=1)
        
        # Results info
        self.results_info = tk.Label(results_frame,
                                   text="Nhập tiêu chí và nhấn tìm kiếm",
                                   bg=ModernStyle.BG_COLOR,
                                   fg=ModernStyle.TEXT_SECONDARY,
                                   font=(ModernStyle.FONT_FAMILY, 10))
        self.results_info.grid(row=2, column=0, columnspan=2, pady=5)
        
        self.update_status("Trang tìm kiếm đã sẵn sàng")
    
    def perform_search(self):
        """Thực hiện tìm kiếm"""
        self.update_status("Đang tìm kiếm...")
        
        try:
            # Get search criteria
            max_rent = float(self.max_rent_var.get()) if self.max_rent_var.get() else None
            min_bedrooms = int(self.min_bedrooms_var.get()) if self.min_bedrooms_var.get() else None
            location = self.location_var.get() if self.location_var.get() else None
            
            # Perform search
            results, search_time = self.search_service.search_apartments(
                max_rent=max_rent,
                min_bedrooms=min_bedrooms,
                location=location
            )
            
            # Update results
            self.load_apartments_to_tree(self.search_tree, results)
            
            # Update info
            info_text = f"Tìm thấy {len(results)} căn hộ (thời gian: {search_time:.3f}s)"
            self.results_info.config(text=info_text)
            
            self.update_status(f"Tìm kiếm hoàn thành - {len(results)} kết quả")
            
        except ValueError as e:
            messagebox.showerror("Lỗi", f"Dữ liệu nhập không hợp lệ: {e}")
            self.update_status("Lỗi tìm kiếm")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {e}")
            self.update_status("Lỗi tìm kiếm")
    
    def search_cheapest(self):
        """Tìm căn hộ rẻ nhất"""
        self.update_status("Đang tìm căn hộ rẻ nhất...")
        results = self.search_service.get_cheapest_apartments(10)
        self.load_apartments_to_tree(self.search_tree, results)
        self.results_info.config(text=f"Top {len(results)} căn hộ rẻ nhất")
        self.update_status("Đã tìm căn hộ rẻ nhất")
    
    def search_most_expensive(self):
        """Tìm căn hộ đắt nhất"""
        self.update_status("Đang tìm căn hộ đắt nhất...")
        results = self.search_service.get_most_expensive_apartments(10)
        self.load_apartments_to_tree(self.search_tree, results)
        self.results_info.config(text=f"Top {len(results)} căn hộ đắt nhất")
        self.update_status("Đã tìm căn hộ đắt nhất")
    
    def quick_search_bedrooms(self, bedrooms):
        """Tìm kiếm nhanh theo số phòng"""
        self.update_status(f"Đang tìm căn hộ {bedrooms} phòng...")
        results = self.search_service.search_by_bedrooms(bedrooms)
        self.load_apartments_to_tree(self.search_tree, results)
        self.results_info.config(text=f"Tìm thấy {len(results)} căn hộ {bedrooms} phòng ngủ")
        self.update_status(f"Đã tìm căn hộ {bedrooms} phòng")
    
    def quick_search_location(self, location):
        """Tìm kiếm nhanh theo vị trí"""
        self.update_status(f"Đang tìm căn hộ tại {location}...")
        results = self.search_service.search_by_location(location)
        self.load_apartments_to_tree(self.search_tree, results)
        self.results_info.config(text=f"Tìm thấy {len(results)} căn hộ tại {location}")
        self.update_status(f"Đã tìm căn hộ tại {location}")
    
    def load_apartments_to_tree(self, tree, apartments):
        """Load danh sách căn hộ vào treeview"""
        # Clear existing items
        for item in tree.get_children():
            tree.delete(item)
        
        # Add apartments
        for apt in apartments:
            status = "✅ Còn trống" if apt.is_available else "❌ Đã thuê"
            tree.insert("", "end", values=(
                apt.apartment_id,
                apt.location,
                f"{apt.bedrooms} phòng",
                f"{apt.monthly_rent:,.0f} VND",
                apt.owner_name,
                status
            )) 
   
    def show_apartments(self):
        """Hiển thị danh sách tất cả căn hộ"""
        self.clear_content()
        self.update_status("Đang tải danh sách căn hộ...")
        
        # Filter frame
        filter_frame = tk.Frame(self.main_content, bg=ModernStyle.BG_COLOR)
        filter_frame.pack(fill=tk.X, pady=10, padx=10)
        
        tk.Label(filter_frame, text="Lọc theo trạng thái:",
                bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                font=(ModernStyle.FONT_FAMILY, 11)).pack(side=tk.LEFT)
        
        self.filter_var = tk.StringVar(value="all")
        filter_combo = ttk.Combobox(filter_frame, textvariable=self.filter_var,
                                  values=["all", "available", "rented"],
                                  state="readonly", width=15)
        filter_combo.pack(side=tk.LEFT, padx=10)
        filter_combo.bind("<<ComboboxSelected>>", self.filter_apartments)
        
        # Refresh button
        refresh_btn = tk.Button(filter_frame,
                              text="🔄 Làm mới",
                              command=self.refresh_apartments,
                              bg=ModernStyle.ACCENT_COLOR,
                              fg=ModernStyle.TEXT_WHITE,
                              font=(ModernStyle.FONT_FAMILY, 10),
                              padx=15, pady=5)
        refresh_btn.pack(side=tk.RIGHT)
        
        # Apartments list
        list_frame = tk.LabelFrame(self.main_content,
                                 text="📋 Danh sách căn hộ",
                                 bg=ModernStyle.BG_COLOR,
                                 fg=ModernStyle.TEXT_PRIMARY,
                                 font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        list_frame.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)
        
        # Treeview
        columns = ("ID", "Vị trí", "Phòng", "Giá thuê", "Chủ nhà", "Trạng thái")
        self.apartments_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=20)
        
        for col in columns:
            self.apartments_tree.heading(col, text=col)
            self.apartments_tree.column(col, width=150)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.apartments_tree.yview)
        h_scrollbar = ttk.Scrollbar(list_frame, orient=tk.HORIZONTAL, command=self.apartments_tree.xview)
        self.apartments_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        self.apartments_tree.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        v_scrollbar.grid(row=0, column=1, sticky="ns", pady=10)
        h_scrollbar.grid(row=1, column=0, sticky="ew", padx=10)
        
        list_frame.grid_rowconfigure(0, weight=1)
        list_frame.grid_columnconfigure(0, weight=1)
        
        # Context menu
        self.create_context_menu()
        
        # Load all apartments
        self.refresh_apartments()
        
        self.update_status("Danh sách căn hộ đã tải xong")
    
    def create_context_menu(self):
        """Tạo context menu cho treeview"""
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="📋 Xem chi tiết", command=self.view_apartment_details)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="✅ Đánh dấu còn trống", command=self.mark_available)
        self.context_menu.add_command(label="❌ Đánh dấu đã thuê", command=self.mark_rented)
        
        self.apartments_tree.bind("<Button-3>", self.show_context_menu)
    
    def show_context_menu(self, event):
        """Hiển thị context menu"""
        item = self.apartments_tree.selection()[0] if self.apartments_tree.selection() else None
        if item:
            self.context_menu.post(event.x_root, event.y_root)
    
    def view_apartment_details(self):
        """Xem chi tiết căn hộ"""
        selection = self.apartments_tree.selection()
        if not selection:
            return
        
        item = selection[0]
        values = self.apartments_tree.item(item, "values")
        
        # Create detail window
        detail_window = tk.Toplevel(self.root)
        detail_window.title(f"Chi tiết căn hộ {values[0]}")
        detail_window.geometry("400x300")
        detail_window.configure(bg=ModernStyle.BG_COLOR)
        
        # Details
        details = [
            ("Mã căn hộ:", values[0]),
            ("Vị trí:", values[1]),
            ("Số phòng ngủ:", values[2]),
            ("Giá thuê:", values[3]),
            ("Chủ nhà:", values[4]),
            ("Trạng thái:", values[5])
        ]
        
        for i, (label, value) in enumerate(details):
            tk.Label(detail_window, text=label,
                    bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                    font=(ModernStyle.FONT_FAMILY, 11, 'bold')).grid(row=i, column=0, sticky="w", padx=20, pady=10)
            
            tk.Label(detail_window, text=value,
                    bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_SECONDARY,
                    font=(ModernStyle.FONT_FAMILY, 11)).grid(row=i, column=1, sticky="w", padx=20, pady=10)
    
    def mark_available(self):
        """Đánh dấu căn hộ còn trống"""
        selection = self.apartments_tree.selection()
        if not selection:
            return
        
        item = selection[0]
        apartment_id = self.apartments_tree.item(item, "values")[0]
        
        try:
            self.apartment_service.mark_as_available(apartment_id)
            messagebox.showinfo("Thành công", f"Đã đánh dấu căn hộ {apartment_id} là còn trống")
            self.refresh_apartments()
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể cập nhật trạng thái: {e}")
    
    def mark_rented(self):
        """Đánh dấu căn hộ đã thuê"""
        selection = self.apartments_tree.selection()
        if not selection:
            return
        
        item = selection[0]
        apartment_id = self.apartments_tree.item(item, "values")[0]
        
        try:
            self.apartment_service.mark_as_rented(apartment_id)
            messagebox.showinfo("Thành công", f"Đã đánh dấu căn hộ {apartment_id} là đã thuê")
            self.refresh_apartments()
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể cập nhật trạng thái: {e}")
    
    def filter_apartments(self, event=None):
        """Lọc căn hộ theo trạng thái"""
        filter_value = self.filter_var.get()
        
        if filter_value == "all":
            apartments = Apartment.get_all_apartments()
        elif filter_value == "available":
            apartments = Apartment.get_available_apartments()
        else:  # rented
            all_apartments = Apartment.get_all_apartments()
            apartments = [apt for apt in all_apartments if not apt.is_available]
        
        self.load_apartments_to_tree(self.apartments_tree, apartments)
    
    def refresh_apartments(self):
        """Làm mới danh sách căn hộ"""
        self.filter_apartments()
        self.update_status("Đã làm mới danh sách căn hộ")
    
    def show_owner_management(self):
        """Hiển thị trang quản lý chủ nhà"""
        self.clear_content()
        self.update_status("Đang tải trang quản lý chủ nhà...")
        
        # Add owner form
        add_frame = tk.LabelFrame(self.main_content,
                                text="👤 Thêm chủ nhà mới",
                                bg=ModernStyle.BG_COLOR,
                                fg=ModernStyle.TEXT_PRIMARY,
                                font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        add_frame.pack(fill=tk.X, pady=10, padx=10)
        
        form_frame = tk.Frame(add_frame, bg=ModernStyle.BG_COLOR)
        form_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Form fields
        fields = [
            ("Mã chủ nhà:", "owner_id"),
            ("Tên:", "name"),
            ("Email:", "email"),
            ("Điện thoại:", "phone")
        ]
        
        self.owner_vars = {}
        for i, (label, var_name) in enumerate(fields):
            tk.Label(form_frame, text=label,
                    bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                    font=(ModernStyle.FONT_FAMILY, 11)).grid(row=i//2, column=(i%2)*2, sticky="w", pady=5, padx=(0, 10))
            
            self.owner_vars[var_name] = tk.StringVar()
            entry = tk.Entry(form_frame, textvariable=self.owner_vars[var_name],
                           font=(ModernStyle.FONT_FAMILY, 11), width=25)
            entry.grid(row=i//2, column=(i%2)*2+1, pady=5, padx=(0, 20), sticky="w")
        
        # Add button
        add_btn = tk.Button(form_frame,
                          text="➕ Thêm chủ nhà",
                          command=self.add_owner,
                          bg=ModernStyle.PRIMARY_COLOR,
                          fg=ModernStyle.TEXT_WHITE,
                          font=(ModernStyle.FONT_FAMILY, 11, 'bold'),
                          padx=20, pady=8)
        add_btn.grid(row=2, column=0, columnspan=4, pady=20)
        
        # Add apartment form
        apt_frame = tk.LabelFrame(self.main_content,
                                text="🏠 Thêm căn hộ mới",
                                bg=ModernStyle.BG_COLOR,
                                fg=ModernStyle.TEXT_PRIMARY,
                                font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        apt_frame.pack(fill=tk.X, pady=10, padx=10)
        
        apt_form_frame = tk.Frame(apt_frame, bg=ModernStyle.BG_COLOR)
        apt_form_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Apartment form fields
        apt_fields = [
            ("Mã căn hộ:", "apartment_id"),
            ("Vị trí:", "location"),
            ("Số phòng ngủ:", "bedrooms"),
            ("Giá thuê (VND):", "monthly_rent"),
            ("Mã chủ nhà:", "owner_id_apt")
        ]
        
        self.apt_vars = {}
        for i, (label, var_name) in enumerate(apt_fields):
            row = i // 2
            col = (i % 2) * 2
            
            tk.Label(apt_form_frame, text=label,
                    bg=ModernStyle.BG_COLOR, fg=ModernStyle.TEXT_PRIMARY,
                    font=(ModernStyle.FONT_FAMILY, 11)).grid(row=row, column=col, sticky="w", pady=5, padx=(0, 10))
            
            self.apt_vars[var_name] = tk.StringVar()
            entry = tk.Entry(apt_form_frame, textvariable=self.apt_vars[var_name],
                           font=(ModernStyle.FONT_FAMILY, 11), width=25)
            entry.grid(row=row, column=col+1, pady=5, padx=(0, 20), sticky="w")
        
        # Add apartment button
        add_apt_btn = tk.Button(apt_form_frame,
                              text="🏠 Thêm căn hộ",
                              command=self.add_apartment,
                              bg=ModernStyle.SECONDARY_COLOR,
                              fg=ModernStyle.TEXT_WHITE,
                              font=(ModernStyle.FONT_FAMILY, 11, 'bold'),
                              padx=20, pady=8)
        add_apt_btn.grid(row=3, column=0, columnspan=4, pady=20)
        
        self.update_status("Trang quản lý chủ nhà đã sẵn sàng")
    
    def add_owner(self):
        """Thêm chủ nhà mới"""
        try:
            owner = self.apartment_service.register_owner(
                self.owner_vars["owner_id"].get(),
                self.owner_vars["name"].get(),
                self.owner_vars["email"].get(),
                self.owner_vars["phone"].get()
            )
            
            messagebox.showinfo("Thành công", f"Đã thêm chủ nhà {owner.name} thành công!")
            
            # Clear form
            for var in self.owner_vars.values():
                var.set("")
                
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể thêm chủ nhà: {e}")
    
    def add_apartment(self):
        """Thêm căn hộ mới"""
        try:
            apartment = self.apartment_service.add_apartment(
                self.apt_vars["apartment_id"].get(),
                self.apt_vars["location"].get(),
                int(self.apt_vars["bedrooms"].get()),
                float(self.apt_vars["monthly_rent"].get()),
                self.apt_vars["owner_id_apt"].get()
            )
            
            messagebox.showinfo("Thành công", f"Đã thêm căn hộ {apartment.apartment_id} thành công!")
            
            # Clear form
            for var in self.apt_vars.values():
                var.set("")
                
        except ValueError as e:
            messagebox.showerror("Lỗi", f"Dữ liệu nhập không hợp lệ: {e}")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể thêm căn hộ: {e}")   
 
    def show_statistics(self):
        """Hiển thị trang thống kê"""
        self.clear_content()
        self.update_status("Đang tải thống kê...")
        
        # Main stats
        apartments = Apartment.get_all_apartments()
        available_apartments = Apartment.get_available_apartments()
        owners = self.apartment_service.get_all_owners()
        
        # Statistics cards
        stats_frame = tk.Frame(self.main_content, bg=ModernStyle.BG_COLOR)
        stats_frame.pack(fill=tk.X, pady=20)
        
        stats = [
            ("Tổng căn hộ", len(apartments), "🏠", ModernStyle.PRIMARY_COLOR),
            ("Còn trống", len(available_apartments), "✅", ModernStyle.SUCCESS_COLOR),
            ("Đã cho thuê", len(apartments) - len(available_apartments), "❌", ModernStyle.SECONDARY_COLOR),
            ("Chủ nhà", len(owners), "👤", ModernStyle.ACCENT_COLOR)
        ]
        
        for i, (title, value, icon, color) in enumerate(stats):
            card = self.create_stat_card(stats_frame, title, value, icon, color)
            card.grid(row=0, column=i, padx=10, sticky="ew")
        
        for i in range(4):
            stats_frame.grid_columnconfigure(i, weight=1)
        
        # Price statistics
        if apartments:
            price_frame = tk.LabelFrame(self.main_content,
                                      text="💰 Thống kê giá thuê",
                                      bg=ModernStyle.BG_COLOR,
                                      fg=ModernStyle.TEXT_PRIMARY,
                                      font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
            price_frame.pack(fill=tk.X, pady=20, padx=10)
            
            rents = [apt.monthly_rent for apt in apartments]
            avg_rent = sum(rents) / len(rents)
            min_rent = min(rents)
            max_rent = max(rents)
            
            price_stats_frame = tk.Frame(price_frame, bg=ModernStyle.BG_COLOR)
            price_stats_frame.pack(fill=tk.X, padx=20, pady=20)
            
            price_stats = [
                ("Trung bình", f"{avg_rent:,.0f} VND", "📊"),
                ("Thấp nhất", f"{min_rent:,.0f} VND", "📉"),
                ("Cao nhất", f"{max_rent:,.0f} VND", "📈")
            ]
            
            for i, (title, value, icon) in enumerate(price_stats):
                frame = tk.Frame(price_stats_frame, bg=ModernStyle.CARD_BG, relief=tk.RAISED, bd=1)
                frame.grid(row=0, column=i, padx=10, sticky="ew")
                
                tk.Label(frame, text=icon,
                        bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY_COLOR,
                        font=(ModernStyle.FONT_FAMILY, 20)).pack(pady=10)
                
                tk.Label(frame, text=value,
                        bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY,
                        font=(ModernStyle.FONT_FAMILY, 12, 'bold')).pack()
                
                tk.Label(frame, text=title,
                        bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_SECONDARY,
                        font=(ModernStyle.FONT_FAMILY, 10)).pack(pady=(0, 10))
            
            for i in range(3):
                price_stats_frame.grid_columnconfigure(i, weight=1)
        
        # Location statistics
        location_frame = tk.LabelFrame(self.main_content,
                                     text="📍 Thống kê theo vị trí",
                                     bg=ModernStyle.BG_COLOR,
                                     fg=ModernStyle.TEXT_PRIMARY,
                                     font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        location_frame.pack(fill=tk.BOTH, expand=True, pady=20, padx=10)
        
        # Location treeview
        loc_columns = ("Vị trí", "Tổng số", "Còn trống", "Đã thuê", "Tỷ lệ trống")
        self.location_tree = ttk.Treeview(location_frame, columns=loc_columns, show="headings", height=10)
        
        for col in loc_columns:
            self.location_tree.heading(col, text=col)
            self.location_tree.column(col, width=120)
        
        # Calculate location stats
        location_stats = {}
        for apt in apartments:
            location_key = apt.location.split(',')[0].strip()
            if location_key not in location_stats:
                location_stats[location_key] = {'total': 0, 'available': 0}
            location_stats[location_key]['total'] += 1
            if apt.is_available:
                location_stats[location_key]['available'] += 1
        
        # Add to treeview
        for location, stats in location_stats.items():
            total = stats['total']
            available = stats['available']
            rented = total - available
            availability_rate = (available / total * 100) if total > 0 else 0
            
            self.location_tree.insert("", "end", values=(
                location,
                total,
                available,
                rented,
                f"{availability_rate:.1f}%"
            ))
        
        # Scrollbar for location tree
        loc_scrollbar = ttk.Scrollbar(location_frame, orient=tk.VERTICAL, command=self.location_tree.yview)
        self.location_tree.configure(yscrollcommand=loc_scrollbar.set)
        
        self.location_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        loc_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        
        self.update_status("Thống kê đã tải xong")
    
    def show_about(self):
        """Hiển thị trang giới thiệu"""
        self.clear_content()
        self.update_status("Đang tải trang giới thiệu...")
        
        # About content
        about_frame = tk.Frame(self.main_content, bg=ModernStyle.BG_COLOR)
        about_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(about_frame,
                             text="🏠 Campus Housing System",
                             bg=ModernStyle.BG_COLOR,
                             fg=ModernStyle.PRIMARY_COLOR,
                             font=(ModernStyle.FONT_FAMILY, 24, 'bold'))
        title_label.pack(pady=20)
        
        # Subtitle
        subtitle_label = tk.Label(about_frame,
                                text="Hệ thống Tìm kiếm Nhà ở Sinh viên",
                                bg=ModernStyle.BG_COLOR,
                                fg=ModernStyle.TEXT_SECONDARY,
                                font=(ModernStyle.FONT_FAMILY, 16))
        subtitle_label.pack(pady=10)
        
        # Description
        description = """
Hệ thống Campus Housing được phát triển để kết nối sinh viên với các chủ nhà,
giúp tìm kiếm và quản lý thông tin căn hộ cho thuê một cách hiệu quả.

🎯 Tính năng chính:
• Tìm kiếm căn hộ theo nhiều tiêu chí
• Quản lý thông tin căn hộ và chủ nhà
• Thống kê và báo cáo chi tiết
• Giao diện thân thiện, dễ sử dụng

🏗️ Công nghệ sử dụng:
• Python với tkinter cho giao diện
• Lập trình hướng đối tượng (OOP)
• Thiết kế theo mô hình MVC

👨‍💻 Phát triển bởi: Campus Housing Team
📅 Phiên bản: 1.0.0
📧 Liên hệ: support@campushousing.com
        """
        
        desc_label = tk.Label(about_frame,
                            text=description,
                            bg=ModernStyle.BG_COLOR,
                            fg=ModernStyle.TEXT_PRIMARY,
                            font=(ModernStyle.FONT_FAMILY, 11),
                            justify=tk.LEFT)
        desc_label.pack(pady=20)
        
        # Features frame
        features_frame = tk.LabelFrame(about_frame,
                                     text="✨ Tính năng nổi bật",
                                     bg=ModernStyle.BG_COLOR,
                                     fg=ModernStyle.TEXT_PRIMARY,
                                     font=(ModernStyle.FONT_FAMILY, 14, 'bold'))
        features_frame.pack(fill=tk.X, pady=20)
        
        features = [
            ("🔍", "Tìm kiếm thông minh", "Tìm kiếm căn hộ theo giá, vị trí, số phòng"),
            ("⚡", "Hiệu suất cao", "Thời gian phản hồi dưới 30 giây"),
            ("🔒", "Bảo mật dữ liệu", "Áp dụng nguyên tắc Encapsulation"),
            ("📊", "Thống kê chi tiết", "Báo cáo và phân tích dữ liệu")
        ]
        
        for i, (icon, title, desc) in enumerate(features):
            feature_frame = tk.Frame(features_frame, bg=ModernStyle.CARD_BG, relief=tk.RAISED, bd=1)
            feature_frame.grid(row=i//2, column=i%2, padx=10, pady=10, sticky="ew")
            
            tk.Label(feature_frame, text=icon,
                    bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY_COLOR,
                    font=(ModernStyle.FONT_FAMILY, 20)).pack(pady=10)
            
            tk.Label(feature_frame, text=title,
                    bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY,
                    font=(ModernStyle.FONT_FAMILY, 12, 'bold')).pack()
            
            tk.Label(feature_frame, text=desc,
                    bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_SECONDARY,
                    font=(ModernStyle.FONT_FAMILY, 10),
                    wraplength=200).pack(pady=(0, 10))
        
        features_frame.grid_columnconfigure(0, weight=1)
        features_frame.grid_columnconfigure(1, weight=1)
        
        self.update_status("Trang giới thiệu đã tải xong")
    
    def initialize_data(self):
        """Khởi tạo dữ liệu mẫu"""
        try:
            # Đăng ký chủ nhà
            owners_data = [
                ("O001", "Nguyễn Văn An", "an@email.com", "0901234567"),
                ("O002", "Trần Thị Bình", "binh@email.com", "0902345678"),
                ("O003", "Lê Văn Cường", "cuong@email.com", "0903456789")
            ]
            
            for owner_data in owners_data:
                self.apartment_service.register_owner(*owner_data)
            
            # Thêm căn hộ mẫu
            apartments_data = [
                ("A001", "Quận 1, TP.HCM - Gần ĐH Kinh tế", 1, 5500000, "O001"),
                ("A002", "Quận 3, TP.HCM - Gần ĐH Khoa học Tự nhiên", 2, 7200000, "O001"),
                ("A003", "Quận 7, TP.HCM - Gần ĐH FPT", 1, 4800000, "O002"),
                ("A004", "Quận Bình Thạnh, TP.HCM - Gần ĐH Bách khoa", 3, 9500000, "O002"),
                ("A005", "Quận 10, TP.HCM - Gần ĐH Y Dược", 2, 6800000, "O003"),
                ("A006", "Quận Tân Bình, TP.HCM - Gần sân bay", 1, 5200000, "O003"),
                ("A007", "Quận 2, TP.HCM - Khu Thảo Điền", 2, 8500000, "O001"),
                ("A008", "Quận 9, TP.HCM - Gần ĐH Quốc gia", 1, 4200000, "O002"),
            ]
            
            for apt_data in apartments_data:
                self.apartment_service.add_apartment(*apt_data)
            
            # Đánh dấu một số căn hộ đã được thuê
            self.apartment_service.mark_as_rented("A002")
            self.apartment_service.mark_as_rented("A004")
            self.apartment_service.mark_as_rented("A007")
            
            if hasattr(self, 'status_label'):
                self.update_status("Dữ liệu mẫu đã được khởi tạo")
            
        except Exception as e:
            if hasattr(self, 'status_label'):
                self.update_status(f"Lỗi khởi tạo dữ liệu: {e}")
            else:
                print(f"Lỗi khởi tạo dữ liệu: {e}")
    
    def run(self):
        """Chạy ứng dụng"""
        self.root.mainloop()

def main():
    """Hàm main"""
    try:
        app = CampusHousingGUI()
        app.run()
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể khởi động ứng dụng: {e}")

if __name__ == "__main__":
    main()