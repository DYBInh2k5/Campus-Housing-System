"""
Web Application cho Hệ thống Tìm kiếm Nhà ở Sinh viên
Sử dụng Flask để tạo giao diện web đẹp mắt
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import json
from datetime import datetime
from models.apartment import Apartment
from models.student import Student
from models.owner import Owner
from services.apartment_service import ApartmentService
from services.search_service import SearchService

app = Flask(__name__)
app.secret_key = 'campus_housing_secret_key_2024'

# Khởi tạo các service
apartment_service = ApartmentService()
search_service = SearchService()

def initialize_sample_data():
    """Khởi tạo dữ liệu mẫu"""
    try:
        # Đăng ký chủ nhà
        owners_data = [
            ("O001", "Nguyễn Văn An", "an@email.com", "0901234567"),
            ("O002", "Trần Thị Bình", "binh@email.com", "0902345678"),
            ("O003", "Lê Văn Cường", "cuong@email.com", "0903456789")
        ]
        
        for owner_data in owners_data:
            apartment_service.register_owner(*owner_data)
        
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
            apartment_service.add_apartment(*apt_data)
        
        # Đánh dấu một số căn hộ đã được thuê
        apartment_service.mark_as_rented("A002")
        apartment_service.mark_as_rented("A004")
        apartment_service.mark_as_rented("A007")
        
        return True
    except Exception as e:
        print(f"Lỗi khởi tạo dữ liệu: {e}")
        return False

# Khởi tạo dữ liệu khi start app
initialize_sample_data()

@app.route('/')
def index():
    """Trang chủ"""
    apartments = Apartment.get_all_apartments()
    available_apartments = Apartment.get_available_apartments()
    owners = apartment_service.get_all_owners()
    
    stats = {
        'total_apartments': len(apartments),
        'available_apartments': len(available_apartments),
        'rented_apartments': len(apartments) - len(available_apartments),
        'total_owners': len(owners)
    }
    
    # Lấy 6 căn hộ mới nhất để hiển thị
    featured_apartments = available_apartments[:6]
    
    return render_template('index.html', stats=stats, apartments=featured_apartments)

@app.route('/search')
def search_page():
    """Trang tìm kiếm"""
    return render_template('search.html')

@app.route('/api/search', methods=['POST'])
def api_search():
    """API tìm kiếm căn hộ"""
    try:
        data = request.get_json()
        
        max_rent = float(data.get('max_rent')) if data.get('max_rent') else None
        min_bedrooms = int(data.get('min_bedrooms')) if data.get('min_bedrooms') else None
        location = data.get('location') if data.get('location') else None
        
        results, search_time = search_service.search_apartments(
            max_rent=max_rent,
            min_bedrooms=min_bedrooms,
            location=location
        )
        
        # Chuyển đổi kết quả thành dict để JSON serialize
        apartments_data = []
        for apt in results:
            apartments_data.append({
                'id': apt.apartment_id,
                'location': apt.location,
                'bedrooms': apt.bedrooms,
                'monthly_rent': apt.monthly_rent,
                'owner_name': apt.owner_name,
                'is_available': apt.is_available
            })
        
        return jsonify({
            'success': True,
            'results': apartments_data,
            'count': len(results),
            'search_time': search_time
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/apartments')
def apartments_page():
    """Trang danh sách tất cả căn hộ"""
    apartments = Apartment.get_all_apartments()
    
    # Chuyển đổi thành dict
    apartments_data = []
    for apt in apartments:
        apartments_data.append({
            'id': apt.apartment_id,
            'location': apt.location,
            'bedrooms': apt.bedrooms,
            'monthly_rent': apt.monthly_rent,
            'owner_name': apt.owner_name,
            'is_available': apt.is_available
        })
    
    return render_template('apartments.html', apartments=apartments_data)

@app.route('/owner')
def owner_page():
    """Trang quản lý cho chủ nhà"""
    return render_template('owner.html')

@app.route('/api/add_apartment', methods=['POST'])
def api_add_apartment():
    """API thêm căn hộ mới"""
    try:
        data = request.get_json()
        
        apartment = apartment_service.add_apartment(
            data['apartment_id'],
            data['location'],
            int(data['bedrooms']),
            float(data['monthly_rent']),
            data['owner_id']
        )
        
        return jsonify({
            'success': True,
            'message': 'Đã thêm căn hộ thành công!',
            'apartment': {
                'id': apartment.apartment_id,
                'location': apartment.location,
                'bedrooms': apartment.bedrooms,
                'monthly_rent': apartment.monthly_rent,
                'owner_name': apartment.owner_name,
                'is_available': apartment.is_available
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/register_owner', methods=['POST'])
def api_register_owner():
    """API đăng ký chủ nhà mới"""
    try:
        data = request.get_json()
        
        owner = apartment_service.register_owner(
            data['owner_id'],
            data['name'],
            data['email'],
            data['phone']
        )
        
        return jsonify({
            'success': True,
            'message': 'Đã đăng ký chủ nhà thành công!',
            'owner': {
                'id': owner.owner_id,
                'name': owner.name,
                'email': owner.email,
                'phone': owner.phone
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/update_apartment_status', methods=['POST'])
def api_update_apartment_status():
    """API cập nhật trạng thái căn hộ"""
    try:
        data = request.get_json()
        apartment_id = data['apartment_id']
        is_available = data['is_available']
        
        if is_available:
            apartment_service.mark_as_available(apartment_id)
        else:
            apartment_service.mark_as_rented(apartment_id)
        
        return jsonify({
            'success': True,
            'message': f'Đã cập nhật trạng thái căn hộ {apartment_id}'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/statistics')
def statistics_page():
    """Trang thống kê"""
    apartments = Apartment.get_all_apartments()
    available_apartments = Apartment.get_available_apartments()
    owners = apartment_service.get_all_owners()
    
    # Thống kê cơ bản
    stats = {
        'total_apartments': len(apartments),
        'available_apartments': len(available_apartments),
        'rented_apartments': len(apartments) - len(available_apartments),
        'total_owners': len(owners)
    }
    
    # Thống kê giá thuê
    if apartments:
        rents = [apt.monthly_rent for apt in apartments]
        stats['avg_rent'] = sum(rents) / len(rents)
        stats['min_rent'] = min(rents)
        stats['max_rent'] = max(rents)
    
    # Thống kê theo quận
    location_stats = {}
    for apt in apartments:
        location_key = apt.location.split(',')[0].strip()  # Lấy quận
        if location_key not in location_stats:
            location_stats[location_key] = {'total': 0, 'available': 0}
        location_stats[location_key]['total'] += 1
        if apt.is_available:
            location_stats[location_key]['available'] += 1
    
    # Thống kê theo số phòng
    bedroom_stats = {}
    for apt in apartments:
        bedrooms = apt.bedrooms
        if bedrooms not in bedroom_stats:
            bedroom_stats[bedrooms] = {'total': 0, 'available': 0}
        bedroom_stats[bedrooms]['total'] += 1
        if apt.is_available:
            bedroom_stats[bedrooms]['available'] += 1
    
    return render_template('statistics.html', 
                         stats=stats, 
                         location_stats=location_stats,
                         bedroom_stats=bedroom_stats)

@app.route('/api/cheapest_apartments')
def api_cheapest_apartments():
    """API lấy căn hộ rẻ nhất"""
    try:
        limit = int(request.args.get('limit', 5))
        results = search_service.get_cheapest_apartments(limit)
        
        apartments_data = []
        for apt in results:
            apartments_data.append({
                'id': apt.apartment_id,
                'location': apt.location,
                'bedrooms': apt.bedrooms,
                'monthly_rent': apt.monthly_rent,
                'owner_name': apt.owner_name,
                'is_available': apt.is_available
            })
        
        return jsonify({
            'success': True,
            'results': apartments_data
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/most_expensive_apartments')
def api_most_expensive_apartments():
    """API lấy căn hộ đắt nhất"""
    try:
        limit = int(request.args.get('limit', 5))
        results = search_service.get_most_expensive_apartments(limit)
        
        apartments_data = []
        for apt in results:
            apartments_data.append({
                'id': apt.apartment_id,
                'location': apt.location,
                'bedrooms': apt.bedrooms,
                'monthly_rent': apt.monthly_rent,
                'owner_name': apt.owner_name,
                'is_available': apt.is_available
            })
        
        return jsonify({
            'success': True,
            'results': apartments_data
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)