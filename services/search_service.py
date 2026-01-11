"""
SearchService - Dịch vụ tìm kiếm căn hộ
Cung cấp các chức năng tìm kiếm theo nhiều tiêu chí khác nhau
"""

from models.apartment import Apartment
import time

class SearchService:
    def __init__(self):
        self.search_history = []  # Lưu lịch sử tìm kiếm
    
    def search_apartments(self, max_rent=None, min_bedrooms=None, location=None, 
                         max_bedrooms=None, only_available=True):
        """
        Tìm kiếm căn hộ theo các tiêu chí
        
        Args:
            max_rent (float, optional): Giá thuê tối đa
            min_bedrooms (int, optional): Số phòng ngủ tối thiểu
            location (str, optional): Vị trí (tìm kiếm gần đúng)
            max_bedrooms (int, optional): Số phòng ngủ tối đa
            only_available (bool): Chỉ tìm căn hộ còn trống
        
        Returns:
            list: Danh sách căn hộ phù hợp
        """
        start_time = time.time()
        
        # Lấy danh sách căn hộ
        if only_available:
            apartments = Apartment.get_available_apartments()
        else:
            apartments = Apartment.get_all_apartments()
        
        results = []
        
        for apartment in apartments:
            # Kiểm tra tiêu chí giá thuê
            if max_rent is not None and apartment.monthly_rent > max_rent:
                continue
            
            # Kiểm tra số phòng ngủ tối thiểu
            if min_bedrooms is not None and apartment.bedrooms < min_bedrooms:
                continue
            
            # Kiểm tra số phòng ngủ tối đa
            if max_bedrooms is not None and apartment.bedrooms > max_bedrooms:
                continue
            
            # Kiểm tra vị trí (tìm kiếm gần đúng)
            if location is not None:
                if location.lower() not in apartment.location.lower():
                    continue
            
            results.append(apartment)
        
        # Tính thời gian tìm kiếm
        search_time = time.time() - start_time
        
        # Lưu lịch sử tìm kiếm
        search_criteria = {
            'max_rent': max_rent,
            'min_bedrooms': min_bedrooms,
            'location': location,
            'max_bedrooms': max_bedrooms,
            'only_available': only_available,
            'results_count': len(results),
            'search_time': search_time,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
        }
        self.search_history.append(search_criteria)
        
        # Kiểm tra yêu cầu phi chức năng (thời gian phản hồi < 30 giây)
        if search_time > 30:
            print(f"Cảnh báo: Thời gian tìm kiếm ({search_time:.2f}s) vượt quá yêu cầu (30s)")
        
        return results, search_time
    
    def search_by_price_range(self, min_rent, max_rent, only_available=True):
        """Tìm kiếm theo khoảng giá"""
        apartments = Apartment.get_available_apartments() if only_available else Apartment.get_all_apartments()
        
        results = [apt for apt in apartments 
                  if min_rent <= apt.monthly_rent <= max_rent]
        
        return results
    
    def search_by_location(self, location, only_available=True):
        """Tìm kiếm theo vị trí"""
        apartments = Apartment.get_available_apartments() if only_available else Apartment.get_all_apartments()
        
        results = [apt for apt in apartments 
                  if location.lower() in apt.location.lower()]
        
        return results
    
    def search_by_bedrooms(self, bedrooms, only_available=True):
        """Tìm kiếm theo số phòng ngủ chính xác"""
        apartments = Apartment.get_available_apartments() if only_available else Apartment.get_all_apartments()
        
        results = [apt for apt in apartments 
                  if apt.bedrooms == bedrooms]
        
        return results
    
    def get_cheapest_apartments(self, limit=5, only_available=True):
        """Lấy danh sách căn hộ rẻ nhất"""
        apartments = Apartment.get_available_apartments() if only_available else Apartment.get_all_apartments()
        
        sorted_apartments = sorted(apartments, key=lambda x: x.monthly_rent)
        return sorted_apartments[:limit]
    
    def get_most_expensive_apartments(self, limit=5, only_available=True):
        """Lấy danh sách căn hộ đắt nhất"""
        apartments = Apartment.get_available_apartments() if only_available else Apartment.get_all_apartments()
        
        sorted_apartments = sorted(apartments, key=lambda x: x.monthly_rent, reverse=True)
        return sorted_apartments[:limit]
    
    def get_search_statistics(self):
        """Lấy thống kê tìm kiếm"""
        if not self.search_history:
            return "Chưa có lịch sử tìm kiếm"
        
        total_searches = len(self.search_history)
        avg_results = sum(search['results_count'] for search in self.search_history) / total_searches
        avg_time = sum(search['search_time'] for search in self.search_history) / total_searches
        
        return f"""
Thống kê tìm kiếm:
- Tổng số lần tìm kiếm: {total_searches}
- Trung bình kết quả mỗi lần: {avg_results:.1f}
- Thời gian tìm kiếm trung bình: {avg_time:.3f}s
        """.strip()
    
    def get_search_history(self, limit=10):
        """Lấy lịch sử tìm kiếm gần nhất"""
        return self.search_history[-limit:] if self.search_history else []