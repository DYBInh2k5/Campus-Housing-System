"""
Demo script để thể hiện các tính năng chính của hệ thống
"""

from models.apartment import Apartment
from models.student import Student
from models.owner import Owner
from services.apartment_service import ApartmentService
from services.search_service import SearchService

def demo_system():
    """Demo các tính năng chính của hệ thống"""
    print("🏠 DEMO HỆ THỐNG TÌM KIẾM NHÀ Ở SINH VIÊN")
    print("=" * 60)
    
    # Khởi tạo các dịch vụ
    apartment_service = ApartmentService()
    search_service = SearchService()
    
    # 1. GIAI ĐOẠN PHÂN TÍCH - Đăng ký chủ nhà
    print("\n📋 1. GIAI ĐOẠN PHÂN TÍCH - Đăng ký các chủ nhà")
    print("-" * 50)
    
    owners_data = [
        ("O001", "Nguyễn Văn An", "an@email.com", "0901234567"),
        ("O002", "Trần Thị Bình", "binh@email.com", "0902345678"),
        ("O003", "Lê Văn Cường", "cuong@email.com", "0903456789")
    ]
    
    for owner_data in owners_data:
        owner = apartment_service.register_owner(*owner_data)
        print(f"✓ Đã đăng ký: {owner.name}")
    
    # 2. MÔ HÌNH HÓA CHỨC NĂNG - Thêm căn hộ (Use-case: Maintain Rental Unit Information)
    print("\n🏢 2. MÔ HÌNH HÓA CHỨC NĂNG - Thêm căn hộ")
    print("-" * 50)
    
    apartments_data = [
        ("A001", "Quận 1, TP.HCM - Gần ĐH Kinh tế", 1, 5500000, "O001"),
        ("A002", "Quận 3, TP.HCM - Gần ĐH Khoa học Tự nhiên", 2, 7200000, "O001"),
        ("A003", "Quận 7, TP.HCM - Gần ĐH FPT", 1, 4800000, "O002"),
        ("A004", "Quận Bình Thạnh, TP.HCM - Gần ĐH Bách khoa", 3, 9500000, "O002"),
        ("A005", "Quận 10, TP.HCM - Gần ĐH Y Dược", 2, 6800000, "O003"),
        ("A006", "Quận Tân Bình, TP.HCM - Gần sân bay", 1, 5200000, "O003"),
    ]
    
    for apt_data in apartments_data:
        apartment = apartment_service.add_apartment(*apt_data)
        print(f"✓ Đã thêm: {apartment.location} - {apartment.monthly_rent:,.0f} VND")
    
    # 3. MÔ HÌNH HÓA CẤU TRÚC - Hiển thị thông tin đối tượng
    print("\n🏗️ 3. MÔ HÌNH HÓA CẤU TRÚC - Thông tin chi tiết căn hộ")
    print("-" * 50)
    
    sample_apartment = Apartment.get_all_apartments()[0]
    print("Thông tin chi tiết một căn hộ:")
    print(sample_apartment.display_info())
    
    # 4. THIẾT KẾ VÀ TRIỂN KHAI OOP - Encapsulation demo
    print("\n💻 4. THIẾT KẾ VÀ TRIỂN KHAI OOP - Demo Encapsulation")
    print("-" * 50)
    
    print("Demo validation giá thuê:")
    try:
        sample_apartment.monthly_rent = -1000000  # Giá âm
    except ValueError as e:
        print(f"✓ Validation thành công: {e}")
    
    print(f"Giá thuê hiện tại: {sample_apartment.monthly_rent:,.0f} VND")
    sample_apartment.monthly_rent = 6000000
    print(f"Giá thuê sau khi cập nhật: {sample_apartment.monthly_rent:,.0f} VND")
    
    # 5. CHỨC NĂNG TÌM KIẾM - Use-case: Search Available Rental Units
    print("\n🔍 5. CHỨC NĂNG TÌM KIẾM - Demo tìm kiếm cho sinh viên")
    print("-" * 50)
    
    # Tạo sinh viên
    student = Student("S001", "Nguyễn Thị Mai", "mai@student.edu.vn", "0904567890")
    print(f"Sinh viên: {student.name}")
    
    # Tìm kiếm theo giá
    print("\n🔸 Tìm kiếm căn hộ giá dưới 6,000,000 VND:")
    results, search_time = search_service.search_apartments(max_rent=6000000)
    print(f"Tìm thấy {len(results)} căn hộ (thời gian: {search_time:.3f}s)")
    for i, apt in enumerate(results, 1):
        print(f"  {i}. {apt.location} - {apt.monthly_rent:,.0f} VND - {apt.bedrooms} phòng")
    
    # Tìm kiếm theo vị trí
    print("\n🔸 Tìm kiếm căn hộ gần trường đại học:")
    results = search_service.search_by_location("ĐH")
    print(f"Tìm thấy {len(results)} căn hộ gần trường ĐH:")
    for i, apt in enumerate(results, 1):
        print(f"  {i}. {apt.location} - {apt.monthly_rent:,.0f} VND")
    
    # Tìm kiếm theo số phòng
    print("\n🔸 Tìm kiếm căn hộ 1 phòng ngủ:")
    results = search_service.search_by_bedrooms(1)
    print(f"Tìm thấy {len(results)} căn hộ 1 phòng:")
    for i, apt in enumerate(results, 1):
        print(f"  {i}. {apt.location} - {apt.monthly_rent:,.0f} VND")
    
    # Top căn hộ rẻ nhất
    print("\n🔸 Top 3 căn hộ rẻ nhất:")
    cheapest = search_service.get_cheapest_apartments(3)
    for i, apt in enumerate(cheapest, 1):
        print(f"  {i}. {apt.location} - {apt.monthly_rent:,.0f} VND")
    
    # 6. QUẢN LÝ TRẠNG THÁI - Đánh dấu đã cho thuê
    print("\n📝 6. QUẢN LÝ TRẠNG THÁI - Cập nhật trạng thái căn hộ")
    print("-" * 50)
    
    # Đánh dấu một số căn hộ đã được thuê
    apartment_service.mark_as_rented("A002")
    apartment_service.mark_as_rented("A004")
    
    print("Đã đánh dấu A002 và A004 là đã cho thuê")
    
    available_count = len(Apartment.get_available_apartments())
    total_count = len(Apartment.get_all_apartments())
    print(f"Căn hộ còn trống: {available_count}/{total_count}")
    
    # 7. KIỂM THỬ VÀ XÁC NHẬN - Thống kê hệ thống
    print("\n📊 7. KIỂM THỬ VÀ XÁC NHẬN - Thống kê hệ thống")
    print("-" * 50)
    
    apartments = Apartment.get_all_apartments()
    available_apartments = Apartment.get_available_apartments()
    owners = apartment_service.get_all_owners()
    
    print(f"📈 Thống kê tổng quan:")
    print(f"  • Tổng số chủ nhà: {len(owners)}")
    print(f"  • Tổng số căn hộ: {len(apartments)}")
    print(f"  • Căn hộ còn trống: {len(available_apartments)}")
    print(f"  • Căn hộ đã cho thuê: {len(apartments) - len(available_apartments)}")
    
    if apartments:
        avg_rent = sum(apt.monthly_rent for apt in apartments) / len(apartments)
        min_rent = min(apt.monthly_rent for apt in apartments)
        max_rent = max(apt.monthly_rent for apt in apartments)
        
        print(f"  • Giá thuê trung bình: {avg_rent:,.0f} VND")
        print(f"  • Giá thuê thấp nhất: {min_rent:,.0f} VND")
        print(f"  • Giá thuê cao nhất: {max_rent:,.0f} VND")
    
    # Thống kê tìm kiếm
    print(f"\n📊 Thống kê tìm kiếm:")
    print(search_service.get_search_statistics())
    
    # 8. YÊU CẦU PHI CHỨC NĂNG - Test hiệu suất
    print("\n⚡ 8. YÊU CẦU PHI CHỨC NĂNG - Test hiệu suất")
    print("-" * 50)
    
    import time
    start_time = time.time()
    
    # Thực hiện tìm kiếm phức tạp
    results, search_time = search_service.search_apartments(
        max_rent=8000000,
        min_bedrooms=1,
        location="Quận"
    )
    
    total_time = time.time() - start_time
    print(f"Tìm kiếm phức tạp: {search_time:.3f}s")
    print(f"Tổng thời gian xử lý: {total_time:.3f}s")
    
    if search_time < 30:
        print("✅ Đáp ứng yêu cầu thời gian phản hồi < 30 giây")
    else:
        print("❌ Không đáp ứng yêu cầu thời gian phản hồi")
    
    print("\n" + "=" * 60)
    print("🎉 DEMO HOÀN THÀNH - Hệ thống hoạt động tốt!")
    print("💡 Hệ thống đã thể hiện đầy đủ các giai đoạn phát triển:")
    print("   ✓ Phân tích yêu cầu")
    print("   ✓ Mô hình hóa chức năng (Use-case)")
    print("   ✓ Mô hình hóa cấu trúc (Class diagram)")
    print("   ✓ Thiết kế và triển khai OOP")
    print("   ✓ Kiểm thử và xác nhận")
    print("=" * 60)

if __name__ == "__main__":
    demo_system()