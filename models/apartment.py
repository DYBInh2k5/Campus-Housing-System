"""
Lớp Apartment - Đại diện cho thông tin căn hộ cho thuê
Áp dụng nguyên tắc Encapsulation trong OOP
"""

class Apartment:
    # Class variable để lưu trữ tất cả căn hộ
    apartments_list = []
    
    def __init__(self, apartment_id, location, bedrooms, monthly_rent, owner_name):
        """
        Constructor khởi tạo thông tin căn hộ
        
        Args:
            apartment_id (str): Mã căn hộ
            location (str): Vị trí căn hộ
            bedrooms (int): Số phòng ngủ
            monthly_rent (float): Giá thuê hàng tháng
            owner_name (str): Tên chủ nhà
        """
        self.__apartment_id = apartment_id
        self.__location = location
        self.__bedrooms = bedrooms
        self.__monthly_rent = monthly_rent
        self.__owner_name = owner_name
        self.__is_available = True  # Mặc định căn hộ còn trống
    
    # Getter methods sử dụng @property
    @property
    def apartment_id(self):
        return self.__apartment_id
    
    @property
    def location(self):
        return self.__location
    
    @property
    def bedrooms(self):
        return self.__bedrooms
    
    @property
    def monthly_rent(self):
        return self.__monthly_rent
    
    @property
    def owner_name(self):
        return self.__owner_name
    
    @property
    def is_available(self):
        return self.__is_available
    
    # Setter methods với validation
    @monthly_rent.setter
    def monthly_rent(self, rent):
        if rent < 0:
            raise ValueError("Giá thuê không thể âm")
        self.__monthly_rent = rent
    
    @bedrooms.setter
    def bedrooms(self, bedrooms):
        if bedrooms < 1:
            raise ValueError("Số phòng ngủ phải lớn hơn 0")
        self.__bedrooms = bedrooms
    
    def set_availability(self, available):
        """Cập nhật trạng thái có sẵn của căn hộ"""
        self.__is_available = available
    
    def display_info(self):
        """Hiển thị thông tin căn hộ"""
        status = "Còn trống" if self.__is_available else "Đã cho thuê"
        return f"""
Mã căn hộ: {self.__apartment_id}
Vị trí: {self.__location}
Số phòng ngủ: {self.__bedrooms}
Giá thuê: {self.__monthly_rent:,.0f} VND/tháng
Chủ nhà: {self.__owner_name}
Trạng thái: {status}
        """.strip()
    
    def __str__(self):
        return f"Apartment({self.__apartment_id}, {self.__location}, {self.__bedrooms} phòng, {self.__monthly_rent:,.0f} VND)"
    
    @classmethod
    def add_apartment(cls, apartment):
        """Thêm căn hộ vào danh sách"""
        cls.apartments_list.append(apartment)
    
    @classmethod
    def remove_apartment(cls, apartment_id):
        """Xóa căn hộ khỏi danh sách"""
        cls.apartments_list = [apt for apt in cls.apartments_list if apt.apartment_id != apartment_id]
    
    @classmethod
    def get_all_apartments(cls):
        """Lấy tất cả căn hộ"""
        return cls.apartments_list
    
    @classmethod
    def get_available_apartments(cls):
        """Lấy danh sách căn hộ còn trống"""
        return [apt for apt in cls.apartments_list if apt.is_available]