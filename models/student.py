"""
Lớp Student - Đại diện cho sinh viên tìm kiếm nhà ở
"""

class Student:
    def __init__(self, student_id, name, email, phone):
        """
        Constructor khởi tạo thông tin sinh viên
        
        Args:
            student_id (str): Mã sinh viên
            name (str): Tên sinh viên
            email (str): Email liên hệ
            phone (str): Số điện thoại
        """
        self.__student_id = student_id
        self.__name = name
        self.__email = email
        self.__phone = phone
        self.__search_criteria = {}
    
    # Getter methods
    @property
    def student_id(self):
        return self.__student_id
    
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
    def search_criteria(self):
        return self.__search_criteria
    
    def set_search_criteria(self, max_rent=None, min_bedrooms=None, preferred_location=None):
        """
        Thiết lập tiêu chí tìm kiếm
        
        Args:
            max_rent (float): Giá thuê tối đa
            min_bedrooms (int): Số phòng ngủ tối thiểu
            preferred_location (str): Vị trí ưa thích
        """
        self.__search_criteria = {
            'max_rent': max_rent,
            'min_bedrooms': min_bedrooms,
            'preferred_location': preferred_location
        }
    
    def display_info(self):
        """Hiển thị thông tin sinh viên"""
        return f"""
Mã sinh viên: {self.__student_id}
Tên: {self.__name}
Email: {self.__email}
Điện thoại: {self.__phone}
        """.strip()
    
    def __str__(self):
        return f"Student({self.__student_id}, {self.__name})"