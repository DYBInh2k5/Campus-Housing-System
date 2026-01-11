"""
ApartmentService - Dịch vụ quản lý căn hộ
Chứa các chức năng CRUD cho căn hộ
"""

from models.apartment import Apartment
from models.owner import Owner

class ApartmentService:
    def __init__(self):
        self.owners = {}  # Dictionary lưu trữ chủ nhà theo ID
    
    def register_owner(self, owner_id, name, email, phone):
        """Đăng ký chủ nhà mới"""
        if owner_id in self.owners:
            raise ValueError(f"Chủ nhà với ID {owner_id} đã tồn tại")
        
        owner = Owner(owner_id, name, email, phone)
        self.owners[owner_id] = owner
        return owner
    
    def add_apartment(self, apartment_id, location, bedrooms, monthly_rent, owner_id):
        """
        Thêm căn hộ mới vào hệ thống
        
        Args:
            apartment_id (str): Mã căn hộ
            location (str): Vị trí
            bedrooms (int): Số phòng ngủ
            monthly_rent (float): Giá thuê hàng tháng
            owner_id (str): Mã chủ nhà
        
        Returns:
            Apartment: Đối tượng căn hộ đã tạo
        """
        # Kiểm tra chủ nhà có tồn tại không
        if owner_id not in self.owners:
            raise ValueError(f"Không tìm thấy chủ nhà với ID: {owner_id}")
        
        # Kiểm tra căn hộ đã tồn tại chưa
        existing_apartments = Apartment.get_all_apartments()
        for apt in existing_apartments:
            if apt.apartment_id == apartment_id:
                raise ValueError(f"Căn hộ với ID {apartment_id} đã tồn tại")
        
        # Tạo căn hộ mới
        owner = self.owners[owner_id]
        apartment = Apartment(apartment_id, location, bedrooms, monthly_rent, owner.name)
        
        # Thêm vào danh sách chung và danh sách của chủ nhà
        Apartment.add_apartment(apartment)
        owner.add_apartment(apartment)
        
        return apartment
    
    def update_apartment(self, apartment_id, location=None, bedrooms=None, monthly_rent=None):
        """
        Cập nhật thông tin căn hộ
        
        Args:
            apartment_id (str): Mã căn hộ cần cập nhật
            location (str, optional): Vị trí mới
            bedrooms (int, optional): Số phòng ngủ mới
            monthly_rent (float, optional): Giá thuê mới
        """
        apartments = Apartment.get_all_apartments()
        apartment = None
        
        for apt in apartments:
            if apt.apartment_id == apartment_id:
                apartment = apt
                break
        
        if not apartment:
            raise ValueError(f"Không tìm thấy căn hộ với ID: {apartment_id}")
        
        # Cập nhật thông tin nếu có
        if location:
            apartment._Apartment__location = location
        if bedrooms:
            apartment.bedrooms = bedrooms
        if monthly_rent:
            apartment.monthly_rent = monthly_rent
        
        return apartment
    
    def delete_apartment(self, apartment_id):
        """
        Xóa căn hộ khỏi hệ thống
        
        Args:
            apartment_id (str): Mã căn hộ cần xóa
        """
        apartments = Apartment.get_all_apartments()
        apartment = None
        
        for apt in apartments:
            if apt.apartment_id == apartment_id:
                apartment = apt
                break
        
        if not apartment:
            raise ValueError(f"Không tìm thấy căn hộ với ID: {apartment_id}")
        
        # Xóa khỏi danh sách chung
        Apartment.remove_apartment(apartment_id)
        
        # Xóa khỏi danh sách của chủ nhà
        for owner in self.owners.values():
            owner.remove_apartment(apartment_id)
        
        return True
    
    def mark_as_rented(self, apartment_id):
        """Đánh dấu căn hộ đã được thuê"""
        apartments = Apartment.get_all_apartments()
        
        for apt in apartments:
            if apt.apartment_id == apartment_id:
                apt.set_availability(False)
                return True
        
        raise ValueError(f"Không tìm thấy căn hộ với ID: {apartment_id}")
    
    def mark_as_available(self, apartment_id):
        """Đánh dấu căn hộ còn trống"""
        apartments = Apartment.get_all_apartments()
        
        for apt in apartments:
            if apt.apartment_id == apartment_id:
                apt.set_availability(True)
                return True
        
        raise ValueError(f"Không tìm thấy căn hộ với ID: {apartment_id}")
    
    def get_owner_apartments(self, owner_id):
        """Lấy danh sách căn hộ của một chủ nhà"""
        if owner_id not in self.owners:
            raise ValueError(f"Không tìm thấy chủ nhà với ID: {owner_id}")
        
        return self.owners[owner_id].owned_apartments
    
    def get_all_owners(self):
        """Lấy danh sách tất cả chủ nhà"""
        return list(self.owners.values())