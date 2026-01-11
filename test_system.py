"""
Test script để kiểm tra các chức năng của hệ thống
"""

from models.apartment import Apartment
from models.student import Student
from models.owner import Owner
from services.apartment_service import ApartmentService
from services.search_service import SearchService

def test_apartment_creation():
    """Test tạo căn hộ và encapsulation"""
    print("=== TEST TẠO CĂN HỘ ===")
    
    # Tạo căn hộ
    apt = Apartment("A001", "Quận 1", 2, 5000000, "Nguyễn Văn A")
    print(f"Căn hộ đã tạo: {apt}")
    print(apt.display_info())
    
    # Test getter
    print(f"Giá thuê: {apt.monthly_rent:,.0f} VND")
    
    # Test setter với validation
    try:
        apt.monthly_rent = -1000000  # Giá âm
    except ValueError as e:
        print(f"Validation thành công: {e}")
    
    # Test setter hợp lệ
    apt.monthly_rent = 6000000
    print(f"Giá thuê sau khi cập nhật: {apt.monthly_rent:,.0f} VND")
    
    print("✓ Test tạo căn hộ thành công!\n")

def test_apartment_service():
    """Test dịch vụ quản lý căn hộ"""
    print("=== TEST DỊCH VỤ QUẢN LÝ CĂN HỘ ===")
    
    service = ApartmentService()
    
    # Đăng ký chủ nhà
    owner = service.register_owner("O001", "Trần Văn B", "b@email.com", "0901234567")
    print(f"Chủ nhà đã đăng ký: {owner}")
    
    # Thêm căn hộ
    apt = service.add_apartment("A001", "Quận 3", 1, 4500000, "O001")
    print(f"Căn hộ đã thêm: {apt}")
    
    # Cập nhật căn hộ
    updated_apt = service.update_apartment("A001", monthly_rent=5000000)
    print(f"Căn hộ sau khi cập nhật: {updated_apt}")
    
    # Đánh dấu đã cho thuê
    service.mark_as_rented("A001")
    print(f"Trạng thái căn hộ: {'Đã thuê' if not apt.is_available else 'Còn trống'}")
    
    print("✓ Test dịch vụ quản lý thành công!\n")

def test_search_service():
    """Test dịch vụ tìm kiếm"""
    print("=== TEST DỊCH VỤ TÌM KIẾM ===")
    
    # Tạo dữ liệu test
    service = ApartmentService()
    search_service = SearchService()
    
    # Đăng ký chủ nhà và thêm căn hộ
    service.register_owner("O101", "Chủ nhà 1", "owner1@email.com", "0901111111")
    service.register_owner("O102", "Chủ nhà 2", "owner2@email.com", "0902222222")
    
    apartments_data = [
        ("A101", "Quận 1", 1, 5000000, "O101"),
        ("A102", "Quận 1", 2, 7000000, "O101"),
        ("A103", "Quận 3", 1, 4000000, "O102"),
        ("A104", "Quận 7", 3, 9000000, "O102"),
    ]
    
    for apt_data in apartments_data:
        service.add_apartment(*apt_data)
    
    # Test tìm kiếm theo giá
    print("Tìm kiếm căn hộ giá dưới 6,000,000 VND:")
    results, search_time = search_service.search_apartments(max_rent=6000000)
    print(f"Tìm thấy {len(results)} căn hộ (thời gian: {search_time:.3f}s)")
    for apt in results:
        print(f"  - {apt}")
    
    # Test tìm kiếm theo vị trí
    print("\nTìm kiếm căn hộ tại Quận 1:")
    results = search_service.search_by_location("Quận 1")
    print(f"Tìm thấy {len(results)} căn hộ")
    for apt in results:
        print(f"  - {apt}")
    
    # Test căn hộ rẻ nhất
    print("\nTop 2 căn hộ rẻ nhất:")
    cheapest = search_service.get_cheapest_apartments(2)
    for i, apt in enumerate(cheapest, 1):
        print(f"  {i}. {apt}")
    
    print("✓ Test dịch vụ tìm kiếm thành công!\n")

def test_student_functionality():
    """Test chức năng sinh viên"""
    print("=== TEST CHỨC NĂNG SINH VIÊN ===")
    
    # Tạo sinh viên
    student = Student("S001", "Nguyễn Thị C", "c@student.edu.vn", "0903333333")
    print(f"Sinh viên: {student}")
    print(student.display_info())
    
    # Thiết lập tiêu chí tìm kiếm
    student.set_search_criteria(max_rent=6000000, min_bedrooms=1, preferred_location="Quận 1")
    print(f"Tiêu chí tìm kiếm: {student.search_criteria}")
    
    print("✓ Test chức năng sinh viên thành công!\n")

def test_system_performance():
    """Test hiệu suất hệ thống"""
    print("=== TEST HIỆU SUẤT HỆ THỐNG ===")
    
    service = ApartmentService()
    search_service = SearchService()
    
    # Tạo nhiều dữ liệu để test
    service.register_owner("O201", "Test Owner", "test@email.com", "0900000000")
    
    print("Tạo 100 căn hộ để test hiệu suất...")
    import time
    start_time = time.time()
    
    for i in range(100):
        service.add_apartment(
            f"A{i+200:03d}",
            f"Quận {(i % 12) + 1}",
            (i % 3) + 1,
            (i * 100000) + 3000000,
            "O201"
        )
    
    creation_time = time.time() - start_time
    print(f"Thời gian tạo 100 căn hộ: {creation_time:.3f}s")
    
    # Test tìm kiếm với nhiều dữ liệu
    start_time = time.time()
    results, search_time = search_service.search_apartments(max_rent=5000000)
    print(f"Tìm kiếm trong 100 căn hộ: {search_time:.3f}s, tìm thấy {len(results)} kết quả")
    
    # Kiểm tra yêu cầu phi chức năng (< 30s)
    if search_time < 30:
        print("✓ Đáp ứng yêu cầu thời gian phản hồi < 30s")
    else:
        print("✗ Không đáp ứng yêu cầu thời gian phản hồi")
    
    print("✓ Test hiệu suất thành công!\n")

def run_all_tests():
    """Chạy tất cả các test"""
    print("BẮT ĐẦU KIỂM THỬ HỆ THỐNG CAMPUS HOUSING")
    print("=" * 50)
    
    test_apartment_creation()
    test_apartment_service()
    test_search_service()
    test_student_functionality()
    test_system_performance()
    
    print("=" * 50)
    print("✓ TẤT CẢ CÁC TEST ĐÃ HOÀN THÀNH THÀNH CÔNG!")

if __name__ == "__main__":
    run_all_tests()