"""
Lớp Owner - Đại diện cho chủ nhà sở hữu căn hộ cho thuê
"""

class Owner:
    def __init__(self, owner_id, name, email, phone):
        """
        Constructor khởi tạo thông tin chủ nhà
        
        Args:
            owner_id (str): Mã chủ nhà
            name (str): Tên chủ nhà
            email (str): Email liên hệ
            phone (str): Số điện thoại
        """
        self.__owner_id = owner_id
        self.__name = name
        self.__email = email
        self.__phone = phone
        self.__owned_apartments = []  # Danh sách căn hộ sở hữu
    
    # Getter methods
    @property
    def owner_id(self):
        return self.__owner_id
    
    @property
    def name(self):
        return self.__name
    
    @property
    def email(self):
        return self.__email
    
    @property
    def phone(self):
        return self.__phone
    
    @property
    def owned_apartments(self):
        return self.__owned_apartments
    
    def add_apartment(self, apartment):
        """Thêm căn hộ vào danh sách sở hữu"""
        self.__owned_apartments.append(apartment)
    
    def remove_apartment(self, apartment_id):
        """Xóa căn hộ khỏi danh sách sở hữu"""
        self.__owned_apartments = [apt for apt in self.__owned_apartments 
                                 if apt.apartment_id != apartment_id]
    
    def get_available_apartments(self):
        """Lấy danh sách căn hộ còn trống của chủ nhà"""
        return [apt for apt in self.__owned_apartments if apt.is_available]
    
    def display_info(self):
        """Hiển thị thông tin chủ nhà"""
        return f"""
Mã chủ nhà: {self.__owner_id}
Tên: {self.__name}
Email: {self.__email}
Điện thoại: {self.__phone}
Số căn hộ sở hữu: {len(self.__owned_apartments)}
        """.strip()
    
    def __str__(self):
        return f"Owner({self.__owner_id}, {self.__name})"