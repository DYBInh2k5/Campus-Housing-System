"""
Hệ thống Tìm kiếm Nhà ở Sinh viên (Campus Housing System)
Phiên bản với thiết kế giao diện đẹp mắt
"""

import time
from models.apartment import Apartment
from models.student import Student
from models.owner import Owner
from services.apartment_service import ApartmentService
from services.search_service import SearchService
from ui.design import UIDesign, Colors, Icons

class BeautifulCampusHousingSystem:
    def __init__(self):
        self.apartment_service = ApartmentService()
        self.search_service = SearchService()
        self.students = {}
        
        # Khởi tạo dữ liệu mẫu
        self.initialize_sample_data()
    
    def initialize_sample_data(self):
        """Khởi tạo dữ liệu mẫu với hiệu ứng loading"""
        UIDesign.print_loading_animation("Khởi tạo dữ liệu hệ thống", 1.5)
        
        try:
            # Đăng ký chủ nhà
            owners_data = [
                ("O001", "Nguyễn Văn An", "an@email.com", "0901234567"),
                ("O002", "Trần Thị Bình", "binh@email.com", "0902345678"),
                ("O003", "Lê Văn Cường", "cuong@email.com", "0903456789")
            ]
            
            for owner_data in owners_data:
                self.apartment_service.register_owner(*owner_data)
            
            # Thêm căn hộ mẫu với thông tin chi tiết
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
            
            UIDesign.print_success_message("Khởi tạo dữ liệu thành công!")
            
        except Exception as e:
            UIDesign.print_error_message(f"Lỗi khởi tạo dữ liệu: {e}")
    
    def display_main_menu(self):
        """Hiển thị menu chính với thiết kế đẹp"""
        UIDesign.print_header(
            f"{Icons.HOME} HỆ THỐNG TÌM KIẾM NHÀ Ở SINH VIÊN {Icons.STUDENT}",
            "Kết nối sinh viên với ngôi nhà lý tưởng"
        )
        
        print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}MENU CHÍNH{Colors.RESET}")
        print("─" * 60)
        
        UIDesign.print_menu_item("1", Icons.OWNER, "Quản lý căn hộ", "Dành cho chủ nhà")
        UIDesign.print_menu_item("2", Icons.SEARCH, "Tìm kiếm căn hộ", "Dành cho sinh viên")
        UIDesign.print_menu_item("3", Icons.HOME, "Hiển thị tất cả căn hộ", "Xem danh sách đầy đủ")
        UIDesign.print_menu_item("4", Icons.CHART, "Thống kê hệ thống", "Báo cáo và phân tích")
        UIDesign.print_menu_item("5", Icons.SPARKLES, "Demo tính năng", "Xem demo đầy đủ")
        UIDesign.print_menu_item("0", Icons.ARROW_LEFT, "Thoát", "Kết thúc chương trình")
        
        print("─" * 60)
    
    def owner_menu(self):
        """Menu dành cho chủ nhà với thiết kế đẹp"""
        while True:
            UIDesign.print_header(
                f"{Icons.OWNER} QUẢN LÝ CĂN HỘ - CHỦ NHÀ",
                "Thêm, sửa, xóa và quản lý căn hộ của bạn"
            )
            
            UIDesign.print_menu_item("1", Icons.HOME, "Thêm căn hộ mới", "Đăng tin cho thuê")
            UIDesign.print_menu_item("2", Icons.GEAR, "Cập nhật thông tin căn hộ", "Sửa thông tin")
            UIDesign.print_menu_item("3", Icons.CROSS, "Xóa căn hộ", "Gỡ tin đăng")
            UIDesign.print_menu_item("4", Icons.RENTED, "Đánh dấu đã cho thuê", "Cập nhật trạng thái")
            UIDesign.print_menu_item("5", Icons.AVAILABLE, "Đánh dấu còn trống", "Mở lại cho thuê")
            UIDesign.print_menu_item("6", Icons.FOLDER, "Xem căn hộ của tôi", "Danh sách sở hữu")
            UIDesign.print_menu_item("7", Icons.USER, "Đăng ký chủ nhà mới", "Tạo tài khoản")
            UIDesign.print_menu_item("0", Icons.ARROW_LEFT, "Quay lại menu chính", "")
            
            choice = UIDesign.get_styled_input("Chọn chức năng", Icons.TARGET, Colors.BRIGHT_YELLOW)
            
            if choice == "1":
                self.add_apartment()
            elif choice == "2":
                self.update_apartment()
            elif choice == "3":
                self.delete_apartment()
            elif choice == "4":
                self.mark_apartment_rented()
            elif choice == "5":
                self.mark_apartment_available()
            elif choice == "6":
                self.view_owner_apartments()
            elif choice == "7":
                self.register_new_owner()
            elif choice == "0":
                break
            else:
                UIDesign.print_error_message("Lựa chọn không hợp lệ!")
            
            if choice != "0":
                input(f"\n{Colors.DIM}Nhấn Enter để tiếp tục...{Colors.RESET}")
    
    def student_menu(self):
        """Menu dành cho sinh viên với thiết kế đẹp"""
        while True:
            UIDesign.print_header(
                f"{Icons.STUDENT} TÌM KIẾM CĂN HỘ - SINH VIÊN",
                "Tìm ngôi nhà hoàn hảo cho cuộc sống sinh viên"
            )
            
            UIDesign.print_menu_item("1", Icons.SEARCH, "Tìm kiếm nâng cao", "Theo nhiều tiêu chí")
            UIDesign.print_menu_item("2", Icons.MONEY, "Tìm theo khoảng giá", "Phù hợp túi tiền")
            UIDesign.print_menu_item("3", Icons.LOCATION, "Tìm theo vị trí", "Gần trường, tiện ích")
            UIDesign.print_menu_item("4", Icons.BEDROOM, "Tìm theo số phòng", "1, 2, 3 phòng ngủ")
            UIDesign.print_menu_item("5", Icons.FIRE, "Căn hộ rẻ nhất", "Tiết kiệm chi phí")
            UIDesign.print_menu_item("6", Icons.DIAMOND, "Căn hộ cao cấp", "Chất lượng tốt nhất")
            UIDesign.print_menu_item("7", Icons.CHART, "Thống kê tìm kiếm", "Lịch sử và phân tích")
            UIDesign.print_menu_item("0", Icons.ARROW_LEFT, "Quay lại menu chính", "")
            
            choice = UIDesign.get_styled_input("Chọn chức năng", Icons.TARGET, Colors.BRIGHT_YELLOW)
            
            if choice == "1":
                self.advanced_search()
            elif choice == "2":
                self.search_by_price_range()
            elif choice == "3":
                self.search_by_location()
            elif choice == "4":
                self.search_by_bedrooms()
            elif choice == "5":
                self.show_cheapest_apartments()
            elif choice == "6":
                self.show_most_expensive_apartments()
            elif choice == "7":
                self.show_search_statistics()
            elif choice == "0":
                break
            else:
                UIDesign.print_error_message("Lựa chọn không hợp lệ!")
            
            if choice != "0":
                input(f"\n{Colors.DIM}Nhấn Enter để tiếp tục...{Colors.RESET}")
    
    def add_apartment(self):
        """Thêm căn hộ mới với giao diện đẹp"""
        UIDesign.print_section_divider("THÊM CĂN HỘ MỚI", Icons.HOME)
        
        try:
            apartment_id = UIDesign.get_styled_input("Mã căn hộ", Icons.DOCUMENT)
            location = UIDesign.get_styled_input("Vị trí", Icons.LOCATION)
            
            bedrooms_str = UIDesign.get_styled_input("Số phòng ngủ", Icons.BEDROOM)
            bedrooms = int(bedrooms_str)
            
            rent_str = UIDesign.get_styled_input("Giá thuê (VND/tháng)", Icons.MONEY)
            monthly_rent = float(rent_str)
            
            owner_id = UIDesign.get_styled_input("Mã chủ nhà", Icons.USER)
            
            UIDesign.print_loading_animation("Đang thêm căn hộ", 1)
            
            apartment = self.apartment_service.add_apartment(
                apartment_id, location, bedrooms, monthly_rent, owner_id
            )
            
            UIDesign.print_success_message("Đã thêm căn hộ thành công!")
            UIDesign.print_apartment_card(apartment)
            
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
        except Exception as e:
            UIDesign.print_error_message(f"Lỗi không xác định: {e}")
    
    def register_new_owner(self):
        """Đăng ký chủ nhà mới với giao diện đẹp"""
        UIDesign.print_section_divider("ĐĂNG KÝ CHỦ NHÀ MỚI", Icons.USER)
        
        try:
            owner_id = UIDesign.get_styled_input("Mã chủ nhà", Icons.DOCUMENT)
            name = UIDesign.get_styled_input("Tên chủ nhà", Icons.USER)
            email = UIDesign.get_styled_input("Email", Icons.MAIL)
            phone = UIDesign.get_styled_input("Số điện thoại", Icons.PHONE)
            
            UIDesign.print_loading_animation("Đang đăng ký", 1)
            
            owner = self.apartment_service.register_owner(owner_id, name, email, phone)
            
            UIDesign.print_success_message("Đã đăng ký chủ nhà thành công!")
            
            # Hiển thị thông tin đẹp
            print(f"┌─────────────────────────────────────────────────────────┐")
            print(f"│ {Colors.BRIGHT_CYAN}{Icons.USER} THÔNG TIN CHỦ NHÀ{Colors.RESET}                                │")
            print(f"├─────────────────────────────────────────────────────────┤")
            print(f"│ {Colors.BRIGHT_WHITE}Mã:{Colors.RESET} {owner.owner_id:<45} │")
            print(f"│ {Colors.BRIGHT_WHITE}Tên:{Colors.RESET} {owner.name:<44} │")
            print(f"│ {Colors.BRIGHT_WHITE}Email:{Colors.RESET} {owner.email:<42} │")
            print(f"│ {Colors.BRIGHT_WHITE}Điện thoại:{Colors.RESET} {owner.phone:<36} │")
            print(f"└─────────────────────────────────────────────────────────┘")
            
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
        except Exception as e:
            UIDesign.print_error_message(f"Lỗi không xác định: {e}")
    
    def advanced_search(self):
        """Tìm kiếm nâng cao với giao diện đẹp"""
        UIDesign.print_section_divider("TÌM KIẾM NÂNG CAO", Icons.SEARCH)
        
        try:
            print(f"{Colors.BRIGHT_WHITE}Nhập tiêu chí tìm kiếm (để trống nếu không giới hạn):{Colors.RESET}")
            print()
            
            max_rent_input = UIDesign.get_styled_input("Giá thuê tối đa (VND)", Icons.MONEY)
            max_rent = float(max_rent_input) if max_rent_input else None
            
            min_bedrooms_input = UIDesign.get_styled_input("Số phòng ngủ tối thiểu", Icons.BEDROOM)
            min_bedrooms = int(min_bedrooms_input) if min_bedrooms_input else None
            
            location_input = UIDesign.get_styled_input("Vị trí", Icons.LOCATION)
            location = location_input if location_input else None
            
            UIDesign.print_loading_animation("Đang tìm kiếm", 1.5)
            
            results, search_time = self.search_service.search_apartments(
                max_rent=max_rent,
                min_bedrooms=min_bedrooms,
                location=location
            )
            
            UIDesign.print_search_result_header(len(results), search_time)
            
            if results:
                for i, apartment in enumerate(results, 1):
                    UIDesign.print_apartment_card(apartment, i)
            else:
                UIDesign.print_info_message("Thử thay đổi tiêu chí tìm kiếm để có kết quả tốt hơn")
                
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi nhập liệu: {e}")
        except Exception as e:
            UIDesign.print_error_message(f"Lỗi không xác định: {e}")
    
    def search_by_price_range(self):
        """Tìm kiếm theo khoảng giá với giao diện đẹp"""
        UIDesign.print_section_divider("TÌM KIẾM THEO KHOẢNG GIÁ", Icons.MONEY)
        
        try:
            min_rent_str = UIDesign.get_styled_input("Giá thuê tối thiểu (VND)", Icons.MONEY)
            min_rent = float(min_rent_str)
            
            max_rent_str = UIDesign.get_styled_input("Giá thuê tối đa (VND)", Icons.MONEY)
            max_rent = float(max_rent_str)
            
            UIDesign.print_loading_animation("Đang tìm kiếm", 1)
            
            results = self.search_service.search_by_price_range(min_rent, max_rent)
            
            price_range = f"{min_rent:,.0f} - {max_rent:,.0f} VND"
            print(f"\n{Icons.SEARCH} {Colors.BOLD}KẾT QUẢ TÌM KIẾM{Colors.RESET}")
            print("─" * 50)
            print(f"{Colors.BRIGHT_GREEN}Tìm thấy {len(results)} căn hộ trong khoảng giá {UIDesign.print_price_tag(min_rent)} - {UIDesign.print_price_tag(max_rent)}{Colors.RESET}")
            print()
            
            if results:
                for i, apartment in enumerate(results, 1):
                    UIDesign.print_apartment_card(apartment, i)
            else:
                UIDesign.print_info_message("Không có căn hộ nào trong khoảng giá này")
                
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi nhập liệu: {e}")
    
    def show_cheapest_apartments(self):
        """Hiển thị căn hộ rẻ nhất với giao diện đẹp"""
        UIDesign.print_section_divider("CĂN HỘ RẺ NHẤT", Icons.FIRE)
        
        try:
            limit_input = UIDesign.get_styled_input("Số lượng căn hộ muốn xem (mặc định 5)", Icons.TROPHY)
            limit = int(limit_input) if limit_input else 5
            
            UIDesign.print_loading_animation("Đang tìm kiếm", 1)
            
            results = self.search_service.get_cheapest_apartments(limit)
            
            print(f"\n{Icons.FIRE} {Colors.BOLD}{Colors.BRIGHT_RED}TOP {len(results)} CĂN HỘ RẺ NHẤT{Colors.RESET}")
            print("─" * 60)
            
            if results:
                for i, apartment in enumerate(results, 1):
                    # Thêm icon ranking
                    if i == 1:
                        rank_icon = f"{Colors.BRIGHT_YELLOW}🥇{Colors.RESET}"
                    elif i == 2:
                        rank_icon = f"{Colors.BRIGHT_WHITE}🥈{Colors.RESET}"
                    elif i == 3:
                        rank_icon = f"{Colors.BRIGHT_RED}🥉{Colors.RESET}"
                    else:
                        rank_icon = f"{Colors.BRIGHT_BLUE}#{i}{Colors.RESET}"
                    
                    print(f"{rank_icon} ", end="")
                    UIDesign.print_apartment_card(apartment)
            else:
                UIDesign.print_info_message("Không có căn hộ nào trong hệ thống")
                
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi nhập liệu: {e}")
    
    def display_all_apartments(self):
        """Hiển thị tất cả căn hộ với giao diện đẹp"""
        UIDesign.print_header(
            f"{Icons.HOME} TẤT CẢ CĂN HỘ TRONG HỆ THỐNG",
            "Danh sách đầy đủ các căn hộ có sẵn"
        )
        
        apartments = Apartment.get_all_apartments()
        available_apartments = Apartment.get_available_apartments()
        
        # Thống kê tổng quan
        print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}THỐNG KÊ TỔNG QUAN{Colors.RESET}")
        print("─" * 50)
        
        stats = [
            (f"{Icons.HOME} Tổng số căn hộ", len(apartments), Colors.BRIGHT_BLUE),
            (f"{Icons.AVAILABLE} Căn hộ còn trống", len(available_apartments), Colors.BRIGHT_GREEN),
            (f"{Icons.RENTED} Căn hộ đã cho thuê", len(apartments) - len(available_apartments), Colors.BRIGHT_RED)
        ]
        
        for title, value, color in stats:
            print(f"{color}{title}: {Colors.BOLD}{value}{Colors.RESET}")
        
        print()
        
        if apartments:
            UIDesign.print_section_divider("DANH SÁCH CĂN HỘ", Icons.FOLDER)
            
            for i, apartment in enumerate(apartments, 1):
                UIDesign.print_apartment_card(apartment, i)
        else:
            UIDesign.print_info_message("Chưa có căn hộ nào trong hệ thống")
    
    def show_system_statistics(self):
        """Hiển thị thống kê hệ thống với giao diện đẹp"""
        UIDesign.print_header(
            f"{Icons.CHART} THỐNG KÊ HỆ THỐNG",
            "Báo cáo chi tiết về hoạt động hệ thống"
        )
        
        apartments = Apartment.get_all_apartments()
        available_apartments = Apartment.get_available_apartments()
        owners = self.apartment_service.get_all_owners()
        
        # Thống kê cơ bản
        print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}📊 THỐNG KÊ TỔNG QUAN{Colors.RESET}")
        print("═" * 60)
        
        basic_stats = [
            ("Tổng số chủ nhà", len(owners), Icons.OWNER, Colors.BRIGHT_BLUE),
            ("Tổng số căn hộ", len(apartments), Icons.HOME, Colors.BRIGHT_CYAN),
            ("Căn hộ còn trống", len(available_apartments), Icons.AVAILABLE, Colors.BRIGHT_GREEN),
            ("Căn hộ đã cho thuê", len(apartments) - len(available_apartments), Icons.RENTED, Colors.BRIGHT_RED)
        ]
        
        for title, value, icon, color in basic_stats:
            print(f"{color}{icon} {title}: {Colors.BOLD}{value}{Colors.RESET}")
        
        print()
        
        # Thống kê giá thuê
        if apartments:
            print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}💰 THỐNG KÊ GIÁ THUÊ{Colors.RESET}")
            print("═" * 60)
            
            rents = [apt.monthly_rent for apt in apartments]
            avg_rent = sum(rents) / len(rents)
            min_rent = min(rents)
            max_rent = max(rents)
            
            price_stats = [
                ("Giá thuê trung bình", f"{avg_rent:,.0f} VND", Icons.CHART, Colors.BRIGHT_YELLOW),
                ("Giá thuê thấp nhất", f"{min_rent:,.0f} VND", Icons.ARROW_DOWN, Colors.BRIGHT_GREEN),
                ("Giá thuê cao nhất", f"{max_rent:,.0f} VND", Icons.ARROW_UP, Colors.BRIGHT_RED)
            ]
            
            for title, value, icon, color in price_stats:
                print(f"{color}{icon} {title}: {Colors.BOLD}{value}{Colors.RESET}")
            
            print()
        
        # Thống kê tìm kiếm
        print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}🔍 THỐNG KÊ TÌM KIẾM{Colors.RESET}")
        print("═" * 60)
        print(self.search_service.get_search_statistics())
        
        # Biểu đồ đơn giản
        if apartments:
            print(f"\n{Colors.BRIGHT_WHITE}{Colors.BOLD}📈 BIỂU ĐỒ TRẠNG THÁI CĂN HỘ{Colors.RESET}")
            print("═" * 60)
            
            available_count = len(available_apartments)
            rented_count = len(apartments) - available_count
            total = len(apartments)
            
            # Thanh tiến trình cho căn hộ còn trống
            available_percent = available_count / total
            available_bar_length = int(40 * available_percent)
            available_bar = "█" * available_bar_length + "░" * (40 - available_bar_length)
            
            print(f"{Colors.BRIGHT_GREEN}Còn trống: [{available_bar}] {available_percent*100:.1f}% ({available_count}/{total}){Colors.RESET}")
            
            # Thanh tiến trình cho căn hộ đã thuê
            rented_percent = rented_count / total
            rented_bar_length = int(40 * rented_percent)
            rented_bar = "█" * rented_bar_length + "░" * (40 - rented_bar_length)
            
            print(f"{Colors.BRIGHT_RED}Đã cho thuê: [{rented_bar}] {rented_percent*100:.1f}% ({rented_count}/{total}){Colors.RESET}")
    
    def run_demo(self):
        """Chạy demo với giao diện đẹp"""
        UIDesign.print_header(
            f"{Icons.SPARKLES} DEMO TÍNH NĂNG HỆ THỐNG",
            "Trải nghiệm đầy đủ các chức năng"
        )
        
        print(f"{Colors.BRIGHT_YELLOW}🎬 Bắt đầu demo tự động...{Colors.RESET}")
        time.sleep(2)
        
        # Demo tìm kiếm
        UIDesign.print_section_divider("DEMO TÌM KIẾM", Icons.SEARCH)
        
        print(f"{Colors.BRIGHT_CYAN}1. Tìm kiếm căn hộ giá dưới 6,000,000 VND{Colors.RESET}")
        UIDesign.print_loading_animation("Đang tìm kiếm", 1)
        
        results, search_time = self.search_service.search_apartments(max_rent=6000000)
        UIDesign.print_search_result_header(len(results), search_time)
        
        for i, apt in enumerate(results[:3], 1):  # Chỉ hiển thị 3 kết quả đầu
            UIDesign.print_apartment_card(apt, i)
        
        time.sleep(2)
        
        print(f"{Colors.BRIGHT_CYAN}2. Top 3 căn hộ rẻ nhất{Colors.RESET}")
        UIDesign.print_loading_animation("Đang phân tích", 1)
        
        cheapest = self.search_service.get_cheapest_apartments(3)
        for i, apt in enumerate(cheapest, 1):
            rank_icons = ["🥇", "🥈", "🥉"]
            print(f"{rank_icons[i-1]} ", end="")
            UIDesign.print_apartment_card(apt)
        
        UIDesign.print_success_message("Demo hoàn thành! Hệ thống hoạt động tốt.")
    
    def run(self):
        """Chạy chương trình chính với giao diện đẹp"""
        UIDesign.print_welcome_banner()
        
        while True:
            self.display_main_menu()
            choice = UIDesign.get_styled_input("Chọn chức năng", Icons.TARGET, Colors.BRIGHT_YELLOW)
            
            if choice == "1":
                self.owner_menu()
            elif choice == "2":
                self.student_menu()
            elif choice == "3":
                self.display_all_apartments()
                input(f"\n{Colors.DIM}Nhấn Enter để tiếp tục...{Colors.RESET}")
            elif choice == "4":
                self.show_system_statistics()
                input(f"\n{Colors.DIM}Nhấn Enter để tiếp tục...{Colors.RESET}")
            elif choice == "5":
                self.run_demo()
                input(f"\n{Colors.DIM}Nhấn Enter để tiếp tục...{Colors.RESET}")
            elif choice == "0":
                UIDesign.print_goodbye_banner()
                break
            else:
                UIDesign.print_error_message("Lựa chọn không hợp lệ!")
                time.sleep(1)

    # Các phương thức còn lại (update_apartment, delete_apartment, etc.) 
    # được implement tương tự với giao diện đẹp
    def update_apartment(self):
        """Cập nhật thông tin căn hộ với giao diện đẹp"""
        UIDesign.print_section_divider("CẬP NHẬT THÔNG TIN CĂN HỘ", Icons.GEAR)
        
        try:
            apartment_id = UIDesign.get_styled_input("Mã căn hộ cần cập nhật", Icons.DOCUMENT)
            
            print(f"\n{Colors.DIM}Để trống nếu không muốn thay đổi:{Colors.RESET}")
            location = UIDesign.get_styled_input("Vị trí mới", Icons.LOCATION)
            location = location if location else None
            
            bedrooms_input = UIDesign.get_styled_input("Số phòng ngủ mới", Icons.BEDROOM)
            bedrooms = int(bedrooms_input) if bedrooms_input else None
            
            rent_input = UIDesign.get_styled_input("Giá thuê mới (VND)", Icons.MONEY)
            monthly_rent = float(rent_input) if rent_input else None
            
            UIDesign.print_loading_animation("Đang cập nhật", 1)
            
            apartment = self.apartment_service.update_apartment(
                apartment_id, location, bedrooms, monthly_rent
            )
            
            UIDesign.print_success_message("Đã cập nhật căn hộ thành công!")
            UIDesign.print_apartment_card(apartment)
            
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
        except Exception as e:
            UIDesign.print_error_message(f"Lỗi không xác định: {e}")
    
    def delete_apartment(self):
        """Xóa căn hộ với giao diện đẹp"""
        UIDesign.print_section_divider("XÓA CĂN HỘ", Icons.CROSS)
        
        try:
            apartment_id = UIDesign.get_styled_input("Mã căn hộ cần xóa", Icons.DOCUMENT)
            
            UIDesign.print_warning_message(f"Bạn có chắc chắn muốn xóa căn hộ {apartment_id}?")
            confirm = UIDesign.get_styled_input("Xác nhận (y/n)", Icons.WARNING, Colors.BRIGHT_RED)
            
            if confirm.lower() == 'y':
                UIDesign.print_loading_animation("Đang xóa", 1)
                self.apartment_service.delete_apartment(apartment_id)
                UIDesign.print_success_message(f"Đã xóa căn hộ {apartment_id} thành công!")
            else:
                UIDesign.print_info_message("Đã hủy thao tác xóa")
                
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
        except Exception as e:
            UIDesign.print_error_message(f"Lỗi không xác định: {e}")
    
    def mark_apartment_rented(self):
        """Đánh dấu căn hộ đã cho thuê với giao diện đẹp"""
        UIDesign.print_section_divider("ĐÁNH DẤU ĐÃ CHO THUÊ", Icons.RENTED)
        
        try:
            apartment_id = UIDesign.get_styled_input("Mã căn hộ", Icons.DOCUMENT)
            
            UIDesign.print_loading_animation("Đang cập nhật trạng thái", 1)
            self.apartment_service.mark_as_rented(apartment_id)
            
            UIDesign.print_success_message(f"Đã đánh dấu căn hộ {apartment_id} là đã cho thuê!")
            
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
    
    def mark_apartment_available(self):
        """Đánh dấu căn hộ còn trống với giao diện đẹp"""
        UIDesign.print_section_divider("ĐÁNH DẤU CÒN TRỐNG", Icons.AVAILABLE)
        
        try:
            apartment_id = UIDesign.get_styled_input("Mã căn hộ", Icons.DOCUMENT)
            
            UIDesign.print_loading_animation("Đang cập nhật trạng thái", 1)
            self.apartment_service.mark_as_available(apartment_id)
            
            UIDesign.print_success_message(f"Đã đánh dấu căn hộ {apartment_id} là còn trống!")
            
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
    
    def view_owner_apartments(self):
        """Xem căn hộ của chủ nhà với giao diện đẹp"""
        UIDesign.print_section_divider("CĂN HỘ CỦA CHỦ NHÀ", Icons.FOLDER)
        
        try:
            owner_id = UIDesign.get_styled_input("Mã chủ nhà", Icons.USER)
            
            UIDesign.print_loading_animation("Đang tải dữ liệu", 1)
            apartments = self.apartment_service.get_owner_apartments(owner_id)
            
            if apartments:
                print(f"\n{Colors.BRIGHT_GREEN}{Icons.SUCCESS} Chủ nhà {owner_id} có {len(apartments)} căn hộ:{Colors.RESET}")
                print()
                
                for i, apartment in enumerate(apartments, 1):
                    UIDesign.print_apartment_card(apartment, i)
            else:
                UIDesign.print_info_message(f"Chủ nhà {owner_id} chưa có căn hộ nào")
                
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
    
    def search_by_location(self):
        """Tìm kiếm theo vị trí với giao diện đẹp"""
        UIDesign.print_section_divider("TÌM KIẾM THEO VỊ TRÍ", Icons.LOCATION)
        
        try:
            location = UIDesign.get_styled_input("Nhập vị trí cần tìm", Icons.LOCATION)
            
            UIDesign.print_loading_animation("Đang tìm kiếm", 1)
            results = self.search_service.search_by_location(location)
            
            UIDesign.print_search_result_header(len(results))
            print(f"{Colors.BRIGHT_CYAN}Kết quả tìm kiếm cho '{location}'{Colors.RESET}")
            print()
            
            if results:
                for i, apartment in enumerate(results, 1):
                    UIDesign.print_apartment_card(apartment, i)
            else:
                UIDesign.print_info_message("Thử tìm kiếm với từ khóa khác")
                
        except Exception as e:
            UIDesign.print_error_message(f"Lỗi: {e}")
    
    def search_by_bedrooms(self):
        """Tìm kiếm theo số phòng ngủ với giao diện đẹp"""
        UIDesign.print_section_divider("TÌM KIẾM THEO SỐ PHÒNG NGỦ", Icons.BEDROOM)
        
        try:
            bedrooms_str = UIDesign.get_styled_input("Số phòng ngủ", Icons.BEDROOM)
            bedrooms = int(bedrooms_str)
            
            UIDesign.print_loading_animation("Đang tìm kiếm", 1)
            results = self.search_service.search_by_bedrooms(bedrooms)
            
            UIDesign.print_search_result_header(len(results))
            print(f"{Colors.BRIGHT_CYAN}Căn hộ có {bedrooms} phòng ngủ{Colors.RESET}")
            print()
            
            if results:
                for i, apartment in enumerate(results, 1):
                    UIDesign.print_apartment_card(apartment, i)
            else:
                UIDesign.print_info_message(f"Không có căn hộ {bedrooms} phòng ngủ")
                
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi nhập liệu: {e}")
    
    def show_most_expensive_apartments(self):
        """Hiển thị căn hộ đắt nhất với giao diện đẹp"""
        UIDesign.print_section_divider("CĂN HỘ CAO CẤP", Icons.DIAMOND)
        
        try:
            limit_input = UIDesign.get_styled_input("Số lượng căn hộ muốn xem (mặc định 5)", Icons.TROPHY)
            limit = int(limit_input) if limit_input else 5
            
            UIDesign.print_loading_animation("Đang tìm kiếm", 1)
            results = self.search_service.get_most_expensive_apartments(limit)
            
            print(f"\n{Icons.DIAMOND} {Colors.BOLD}{Colors.BRIGHT_MAGENTA}TOP {len(results)} CĂN HỘ CAO CẤP{Colors.RESET}")
            print("─" * 60)
            
            if results:
                for i, apartment in enumerate(results, 1):
                    if i == 1:
                        rank_icon = f"{Colors.BRIGHT_YELLOW}👑{Colors.RESET}"
                    elif i == 2:
                        rank_icon = f"{Colors.BRIGHT_WHITE}💎{Colors.RESET}"
                    elif i == 3:
                        rank_icon = f"{Colors.BRIGHT_RED}⭐{Colors.RESET}"
                    else:
                        rank_icon = f"{Colors.BRIGHT_BLUE}#{i}{Colors.RESET}"
                    
                    print(f"{rank_icon} ", end="")
                    UIDesign.print_apartment_card(apartment)
            else:
                UIDesign.print_info_message("Không có căn hộ nào trong hệ thống")
                
        except ValueError as e:
            UIDesign.print_error_message(f"Lỗi nhập liệu: {e}")
    
    def show_search_statistics(self):
        """Hiển thị thống kê tìm kiếm với giao diện đẹp"""
        UIDesign.print_section_divider("THỐNG KÊ TÌM KIẾM", Icons.CHART)
        
        print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}📊 THỐNG KÊ HOẠT ĐỘNG TÌM KIẾM{Colors.RESET}")
        print("═" * 60)
        print(self.search_service.get_search_statistics())
        
        # Hiển thị lịch sử tìm kiếm gần nhất
        history = self.search_service.get_search_history(5)
        if history:
            print(f"\n{Colors.BRIGHT_WHITE}{Colors.BOLD}🕒 LỊCH SỬ TÌM KIẾM GẦN NHẤT{Colors.RESET}")
            print("═" * 60)
            
            for i, search in enumerate(history, 1):
                timestamp = search['timestamp']
                results_count = search['results_count']
                search_time = search['search_time']
                
                print(f"{Colors.BRIGHT_CYAN}{i}.{Colors.RESET} {Colors.DIM}{timestamp}{Colors.RESET} - "
                      f"{Colors.BRIGHT_GREEN}{results_count} kết quả{Colors.RESET} - "
                      f"{Colors.BRIGHT_YELLOW}{search_time:.3f}s{Colors.RESET}")
        else:
            UIDesign.print_info_message("Chưa có lịch sử tìm kiếm")

if __name__ == "__main__":
    system = BeautifulCampusHousingSystem()
    system.run()