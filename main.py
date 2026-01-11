"""
Hệ thống Tìm kiếm Nhà ở Sinh viên (Campus Housing System)
Chương trình chính với giao diện console
"""

from models.apartment import Apartment
from models.student import Student
from models.owner import Owner
from services.apartment_service import ApartmentService
from services.search_service import SearchService

class CampusHousingSystem:
    def __init__(self):
        self.apartment_service = ApartmentService()
        self.search_service = SearchService()
        self.students = {}  # Dictionary lưu trữ sinh viên
        
        # Khởi tạo dữ liệu mẫu
        self.initialize_sample_data()
    
    def initialize_sample_data(self):
        """Khởi tạo dữ liệu mẫu để test hệ thống"""
        try:
            # Đăng ký chủ nhà
            self.apartment_service.register_owner("O001", "Nguyễn Văn An", "an@email.com", "0901234567")
            self.apartment_service.register_owner("O002", "Trần Thị Bình", "binh@email.com", "0902345678")
            self.apartment_service.register_owner("O003", "Lê Văn Cường", "cuong@email.com", "0903456789")
            
            # Thêm căn hộ mẫu
            apartments_data = [
                ("A001", "Quận 1, TP.HCM", 1, 5000000, "O001"),
                ("A002", "Quận 3, TP.HCM", 2, 7000000, "O001"),
                ("A003", "Quận 7, TP.HCM", 1, 4500000, "O002"),
                ("A004", "Quận Bình Thạnh, TP.HCM", 3, 9000000, "O002"),
                ("A005", "Quận 10, TP.HCM", 2, 6500000, "O003"),
                ("A006", "Quận Tân Bình, TP.HCM", 1, 5500000, "O003"),
            ]
            
            for apt_data in apartments_data:
                self.apartment_service.add_apartment(*apt_data)
            
            # Đánh dấu một số căn hộ đã được thuê
            self.apartment_service.mark_as_rented("A002")
            self.apartment_service.mark_as_rented("A004")
            
            print("✓ Đã khởi tạo dữ liệu mẫu thành công!")
            
        except Exception as e:
            print(f"Lỗi khởi tạo dữ liệu: {e}")
    
    def display_menu(self):
        """Hiển thị menu chính"""
        print("\n" + "="*50)
        print("HỆ THỐNG TÌM KIẾM NHÀ Ở SINH VIÊN")
        print("="*50)
        print("1. Quản lý căn hộ (Dành cho chủ nhà)")
        print("2. Tìm kiếm căn hộ (Dành cho sinh viên)")
        print("3. Hiển thị tất cả căn hộ")
        print("4. Thống kê hệ thống")
        print("0. Thoát")
        print("="*50)
    
    def owner_menu(self):
        """Menu dành cho chủ nhà"""
        while True:
            print("\n" + "-"*30)
            print("QUẢN LÝ CĂN HỘ - CHỦ NHÀ")
            print("-"*30)
            print("1. Thêm căn hộ mới")
            print("2. Cập nhật thông tin căn hộ")
            print("3. Xóa căn hộ")
            print("4. Đánh dấu đã cho thuê")
            print("5. Đánh dấu còn trống")
            print("6. Xem căn hộ của tôi")
            print("7. Đăng ký chủ nhà mới")
            print("0. Quay lại menu chính")
            
            choice = input("Chọn chức năng: ").strip()
            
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
                print("Lựa chọn không hợp lệ!")
    
    def student_menu(self):
        """Menu dành cho sinh viên"""
        while True:
            print("\n" + "-"*30)
            print("TÌM KIẾM CĂN HỘ - SINH VIÊN")
            print("-"*30)
            print("1. Tìm kiếm theo tiêu chí")
            print("2. Tìm kiếm theo khoảng giá")
            print("3. Tìm kiếm theo vị trí")
            print("4. Tìm kiếm theo số phòng")
            print("5. Căn hộ rẻ nhất")
            print("6. Căn hộ đắt nhất")
            print("7. Thống kê tìm kiếm")
            print("0. Quay lại menu chính")
            
            choice = input("Chọn chức năng: ").strip()
            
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
                print("Lựa chọn không hợp lệ!")
    
    def add_apartment(self):
        """Thêm căn hộ mới"""
        try:
            print("\n--- THÊM CĂN HỘ MỚI ---")
            apartment_id = input("Mã căn hộ: ").strip()
            location = input("Vị trí: ").strip()
            bedrooms = int(input("Số phòng ngủ: "))
            monthly_rent = float(input("Giá thuê (VND/tháng): "))
            owner_id = input("Mã chủ nhà: ").strip()
            
            apartment = self.apartment_service.add_apartment(
                apartment_id, location, bedrooms, monthly_rent, owner_id
            )
            
            print(f"✓ Đã thêm căn hộ thành công!")
            print(apartment.display_info())
            
        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
    
    def register_new_owner(self):
        """Đăng ký chủ nhà mới"""
        try:
            print("\n--- ĐĂNG KÝ CHỦ NHÀ MỚI ---")
            owner_id = input("Mã chủ nhà: ").strip()
            name = input("Tên chủ nhà: ").strip()
            email = input("Email: ").strip()
            phone = input("Số điện thoại: ").strip()
            
            owner = self.apartment_service.register_owner(owner_id, name, email, phone)
            print(f"✓ Đã đăng ký chủ nhà thành công!")
            print(owner.display_info())
            
        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
    
    def advanced_search(self):
        """Tìm kiếm nâng cao theo nhiều tiêu chí"""
        try:
            print("\n--- TÌM KIẾM NÂNG CAO ---")
            
            # Nhập tiêu chí tìm kiếm
            max_rent_input = input("Giá thuê tối đa (VND, để trống nếu không giới hạn): ").strip()
            max_rent = float(max_rent_input) if max_rent_input else None
            
            min_bedrooms_input = input("Số phòng ngủ tối thiểu (để trống nếu không giới hạn): ").strip()
            min_bedrooms = int(min_bedrooms_input) if min_bedrooms_input else None
            
            location_input = input("Vị trí (để trống nếu không giới hạn): ").strip()
            location = location_input if location_input else None
            
            # Thực hiện tìm kiếm
            results, search_time = self.search_service.search_apartments(
                max_rent=max_rent,
                min_bedrooms=min_bedrooms,
                location=location
            )
            
            # Hiển thị kết quả
            print(f"\n--- KẾT QUẢ TÌM KIẾM ---")
            print(f"Tìm thấy {len(results)} căn hộ phù hợp (thời gian: {search_time:.3f}s)")
            
            if results:
                for i, apartment in enumerate(results, 1):
                    print(f"\n{i}. {apartment.display_info()}")
            else:
                print("Không tìm thấy căn hộ nào phù hợp với tiêu chí.")
                
        except ValueError as e:
            print(f"Lỗi nhập liệu: {e}")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
    
    def search_by_price_range(self):
        """Tìm kiếm theo khoảng giá"""
        try:
            print("\n--- TÌM KIẾM THEO KHOẢNG GIÁ ---")
            min_rent = float(input("Giá thuê tối thiểu (VND): "))
            max_rent = float(input("Giá thuê tối đa (VND): "))
            
            results = self.search_service.search_by_price_range(min_rent, max_rent)
            
            print(f"\nTìm thấy {len(results)} căn hộ trong khoảng giá {min_rent:,.0f} - {max_rent:,.0f} VND")
            
            for i, apartment in enumerate(results, 1):
                print(f"\n{i}. {apartment.display_info()}")
                
        except ValueError as e:
            print(f"Lỗi nhập liệu: {e}")
    
    def display_all_apartments(self):
        """Hiển thị tất cả căn hộ"""
        apartments = Apartment.get_all_apartments()
        available_apartments = Apartment.get_available_apartments()
        
        print(f"\n--- TẤT CẢ CĂN HỘ TRONG HỆ THỐNG ---")
        print(f"Tổng số căn hộ: {len(apartments)}")
        print(f"Căn hộ còn trống: {len(available_apartments)}")
        print(f"Căn hộ đã cho thuê: {len(apartments) - len(available_apartments)}")
        
        if apartments:
            for i, apartment in enumerate(apartments, 1):
                print(f"\n{i}. {apartment.display_info()}")
        else:
            print("Chưa có căn hộ nào trong hệ thống.")
    
    def update_apartment(self):
        """Cập nhật thông tin căn hộ"""
        try:
            print("\n--- CẬP NHẬT THÔNG TIN CĂN HỘ ---")
            apartment_id = input("Mã căn hộ cần cập nhật: ").strip()
            
            location = input("Vị trí mới (để trống nếu không thay đổi): ").strip()
            location = location if location else None
            
            bedrooms_input = input("Số phòng ngủ mới (để trống nếu không thay đổi): ").strip()
            bedrooms = int(bedrooms_input) if bedrooms_input else None
            
            rent_input = input("Giá thuê mới (để trống nếu không thay đổi): ").strip()
            monthly_rent = float(rent_input) if rent_input else None
            
            apartment = self.apartment_service.update_apartment(
                apartment_id, location, bedrooms, monthly_rent
            )
            
            print(f"✓ Đã cập nhật căn hộ thành công!")
            print(apartment.display_info())
            
        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
    
    def delete_apartment(self):
        """Xóa căn hộ"""
        try:
            print("\n--- XÓA CĂN HỘ ---")
            apartment_id = input("Mã căn hộ cần xóa: ").strip()
            
            confirm = input(f"Bạn có chắc chắn muốn xóa căn hộ {apartment_id}? (y/n): ").strip().lower()
            if confirm == 'y':
                self.apartment_service.delete_apartment(apartment_id)
                print(f"✓ Đã xóa căn hộ {apartment_id} thành công!")
            else:
                print("Đã hủy thao tác xóa.")
                
        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
    
    def mark_apartment_rented(self):
        """Đánh dấu căn hộ đã cho thuê"""
        try:
            print("\n--- ĐÁNH DẤU ĐÃ CHO THUÊ ---")
            apartment_id = input("Mã căn hộ: ").strip()
            
            self.apartment_service.mark_as_rented(apartment_id)
            print(f"✓ Đã đánh dấu căn hộ {apartment_id} là đã cho thuê!")
            
        except ValueError as e:
            print(f"Lỗi: {e}")
    
    def mark_apartment_available(self):
        """Đánh dấu căn hộ còn trống"""
        try:
            print("\n--- ĐÁNH DẤU CÒN TRỐNG ---")
            apartment_id = input("Mã căn hộ: ").strip()
            
            self.apartment_service.mark_as_available(apartment_id)
            print(f"✓ Đã đánh dấu căn hộ {apartment_id} là còn trống!")
            
        except ValueError as e:
            print(f"Lỗi: {e}")
    
    def view_owner_apartments(self):
        """Xem căn hộ của chủ nhà"""
        try:
            print("\n--- CĂN HỘ CỦA CHỦ NHÀ ---")
            owner_id = input("Mã chủ nhà: ").strip()
            
            apartments = self.apartment_service.get_owner_apartments(owner_id)
            
            if apartments:
                print(f"Chủ nhà {owner_id} có {len(apartments)} căn hộ:")
                for i, apartment in enumerate(apartments, 1):
                    print(f"\n{i}. {apartment.display_info()}")
            else:
                print(f"Chủ nhà {owner_id} chưa có căn hộ nào.")
                
        except ValueError as e:
            print(f"Lỗi: {e}")
    
    def search_by_location(self):
        """Tìm kiếm theo vị trí"""
        try:
            print("\n--- TÌM KIẾM THEO VỊ TRÍ ---")
            location = input("Nhập vị trí cần tìm: ").strip()
            
            results = self.search_service.search_by_location(location)
            
            print(f"\nTìm thấy {len(results)} căn hộ tại '{location}'")
            
            for i, apartment in enumerate(results, 1):
                print(f"\n{i}. {apartment.display_info()}")
                
        except Exception as e:
            print(f"Lỗi: {e}")
    
    def search_by_bedrooms(self):
        """Tìm kiếm theo số phòng ngủ"""
        try:
            print("\n--- TÌM KIẾM THEO SỐ PHÒNG NGỦ ---")
            bedrooms = int(input("Số phòng ngủ: "))
            
            results = self.search_service.search_by_bedrooms(bedrooms)
            
            print(f"\nTìm thấy {len(results)} căn hộ có {bedrooms} phòng ngủ")
            
            for i, apartment in enumerate(results, 1):
                print(f"\n{i}. {apartment.display_info()}")
                
        except ValueError as e:
            print(f"Lỗi nhập liệu: {e}")
    
    def show_cheapest_apartments(self):
        """Hiển thị căn hộ rẻ nhất"""
        try:
            limit_input = input("Số lượng căn hộ muốn xem (mặc định 5): ").strip()
            limit = int(limit_input) if limit_input else 5
            
            results = self.search_service.get_cheapest_apartments(limit)
            
            print(f"\n--- {len(results)} CĂN HỘ RẺ NHẤT ---")
            
            for i, apartment in enumerate(results, 1):
                print(f"\n{i}. {apartment.display_info()}")
                
        except ValueError as e:
            print(f"Lỗi nhập liệu: {e}")
    
    def show_most_expensive_apartments(self):
        """Hiển thị căn hộ đắt nhất"""
        try:
            limit_input = input("Số lượng căn hộ muốn xem (mặc định 5): ").strip()
            limit = int(limit_input) if limit_input else 5
            
            results = self.search_service.get_most_expensive_apartments(limit)
            
            print(f"\n--- {len(results)} CĂN HỘ ĐẮT NHẤT ---")
            
            for i, apartment in enumerate(results, 1):
                print(f"\n{i}. {apartment.display_info()}")
                
        except ValueError as e:
            print(f"Lỗi nhập liệu: {e}")
    
    def show_search_statistics(self):
        """Hiển thị thống kê tìm kiếm"""
        print(self.search_service.get_search_statistics())
        
        # Hiển thị lịch sử tìm kiếm gần nhất
        history = self.search_service.get_search_history(5)
        if history:
            print(f"\n--- 5 LẦN TÌM KIẾM GẦN NHẤT ---")
            for i, search in enumerate(history, 1):
                print(f"{i}. {search['timestamp']} - {search['results_count']} kết quả - {search['search_time']:.3f}s")
    
    def show_system_statistics(self):
        """Hiển thị thống kê hệ thống"""
        apartments = Apartment.get_all_apartments()
        available_apartments = Apartment.get_available_apartments()
        owners = self.apartment_service.get_all_owners()
        
        print(f"\n--- THỐNG KÊ HỆ THỐNG ---")
        print(f"Tổng số chủ nhà: {len(owners)}")
        print(f"Tổng số căn hộ: {len(apartments)}")
        print(f"Căn hộ còn trống: {len(available_apartments)}")
        print(f"Căn hộ đã cho thuê: {len(apartments) - len(available_apartments)}")
        
        if apartments:
            avg_rent = sum(apt.monthly_rent for apt in apartments) / len(apartments)
            min_rent = min(apt.monthly_rent for apt in apartments)
            max_rent = max(apt.monthly_rent for apt in apartments)
            
            print(f"Giá thuê trung bình: {avg_rent:,.0f} VND")
            print(f"Giá thuê thấp nhất: {min_rent:,.0f} VND")
            print(f"Giá thuê cao nhất: {max_rent:,.0f} VND")
        
        # Thống kê tìm kiếm
        print(self.search_service.get_search_statistics())
    
    def run(self):
        """Chạy chương trình chính"""
        print("Chào mừng đến với Hệ thống Tìm kiếm Nhà ở Sinh viên!")
        
        while True:
            self.display_menu()
            choice = input("Chọn chức năng: ").strip()
            
            if choice == "1":
                self.owner_menu()
            elif choice == "2":
                self.student_menu()
            elif choice == "3":
                self.display_all_apartments()
            elif choice == "4":
                self.show_system_statistics()
            elif choice == "0":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            else:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    system = CampusHousingSystem()
    system.run()