# 🏠 Campus Housing System - Hệ thống Tìm kiếm Nhà ở Sinh viên

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GUI](https://img.shields.io/badge/GUI-Tkinter-orange.svg)](https://docs.python.org/3/library/tkinter.html)

## 📋 Mô tả dự án

**Campus Housing System** là một hệ thống tìm kiếm và quản lý nhà ở dành cho sinh viên, được phát triển bằng Python với giao diện đồ họa hiện đại. Hệ thống giúp kết nối sinh viên với các chủ nhà, tạo ra một nền tảng hiệu quả để tìm kiếm và quản lý thông tin căn hộ cho thuê.

## ✨ Tính năng chính

### 🎓 Dành cho Sinh viên
- 🔍 **Tìm kiếm thông minh**: Tìm kiếm căn hộ theo giá, vị trí, số phòng ngủ
- ⚡ **Tìm kiếm nhanh**: Các bộ lọc sẵn có (rẻ nhất, đắt nhất, theo số phòng)
- 📊 **Thống kê chi tiết**: Xem thông tin thị trường nhà ở
- 🎯 **Kết quả chính xác**: Thời gian phản hồi dưới 30 giây

### 🏢 Dành cho Chủ nhà
- ➕ **Quản lý căn hộ**: Thêm, sửa, xóa thông tin căn hộ
- 📝 **Cập nhật trạng thái**: Đánh dấu căn hộ đã thuê/còn trống
- 👤 **Quản lý thông tin**: Đăng ký và quản lý hồ sơ chủ nhà
- 📈 **Theo dõi hiệu quả**: Thống kê căn hộ của bạn

### 🖥️ Giao diện người dùng
- 🎨 **Thiết kế hiện đại**: Giao diện đẹp mắt, thân thiện
- 📱 **Dễ sử dụng**: Navigation đơn giản, trực quan
- 🔄 **Cập nhật realtime**: Dữ liệu được cập nhật ngay lập tức
- 📊 **Dashboard tổng quan**: Thống kê và báo cáo chi tiết

## 🚀 Cách cài đặt và chạy

### Yêu cầu hệ thống
- Python 3.8 trở lên
- Tkinter (thường có sẵn với Python)
- Các thư viện Python cơ bản

### Cài đặt

1. **Clone repository**
```bash
git clone https://github.com/yourusername/campus-housing-system.git
cd campus-housing-system
```

2. **Cài đặt dependencies** (nếu cần)
```bash
pip install -r requirements.txt
```

3. **Chạy ứng dụng**

**Giao diện đồ họa (Khuyến nghị):**
```bash
python simple_gui.py
```

**Giao diện console:**
```bash
python main.py
```

**Demo tính năng:**
```bash
python demo.py
```

**Chạy tests:**
```bash
python test_system.py
```

## 📁 Cấu trúc dự án

```
campus-housing-system/
├── 📁 models/                 # Các lớp đối tượng chính
│   ├── apartment.py          # Lớp Apartment
│   ├── student.py            # Lớp Student
│   └── owner.py              # Lớp Owner
├── 📁 services/              # Logic nghiệp vụ
│   ├── apartment_service.py  # Dịch vụ quản lý căn hộ
│   └── search_service.py     # Dịch vụ tìm kiếm
├── 📁 ui/                    # Giao diện người dùng
│   └── design.py             # Thiết kế UI components
├── 🖥️ simple_gui.py          # Ứng dụng GUI chính (Khuyến nghị)
├── 🖥️ gui_app.py             # Ứng dụng GUI nâng cao
├── 💻 main.py                # Ứng dụng console
├── 🌐 web_app.py             # Ứng dụng web (Flask)
├── 🎬 demo.py                # Demo tính năng
├── 🧪 test_system.py         # Test cases
├── 📚 README.md              # Tài liệu này
├── 📋 requirements.txt       # Dependencies
└── 📄 PROJECT_SUMMARY.md     # Tóm tắt chi tiết dự án
```

## 🎯 Hướng dẫn sử dụng

### 1. Khởi động ứng dụng
Chạy `python simple_gui.py` để mở giao diện chính

### 2. Trang chủ
- Xem thống kê tổng quan hệ thống
- Danh sách căn hộ mới nhất
- Thông tin nhanh về tình trạng thị trường

### 3. Tìm kiếm căn hộ
- **Tìm kiếm nâng cao**: Nhập tiêu chí chi tiết
- **Tìm kiếm nhanh**: Sử dụng các nút lọc sẵn có
- **Xem kết quả**: Danh sách căn hộ phù hợp với thông tin đầy đủ

### 4. Quản lý (Dành cho chủ nhà)
- **Đăng ký chủ nhà**: Tạo tài khoản mới
- **Thêm căn hộ**: Đăng tin cho thuê
- **Cập nhật thông tin**: Sửa đổi thông tin căn hộ

## 🏗️ Kiến trúc hệ thống

### Nguyên tắc thiết kế
- **OOP (Object-Oriented Programming)**: Áp dụng đầy đủ các nguyên tắc lập trình hướng đối tượng
- **MVC Pattern**: Tách biệt Model, View, Controller
- **Encapsulation**: Bảo vệ dữ liệu với private attributes
- **Modularity**: Cấu trúc module hóa, dễ bảo trì và mở rộng

### Các lớp chính
- **Apartment**: Quản lý thông tin căn hộ
- **Student**: Thông tin sinh viên tìm nhà
- **Owner**: Thông tin chủ nhà cho thuê
- **ApartmentService**: Dịch vụ CRUD căn hộ
- **SearchService**: Dịch vụ tìm kiếm và lọc

## 📊 Tính năng nổi bật

### 🔍 Tìm kiếm thông minh
- Tìm kiếm theo nhiều tiêu chí đồng thời
- Hỗ trợ tìm kiếm mờ (fuzzy search)
- Sắp xếp kết quả theo độ phù hợp

### ⚡ Hiệu suất cao
- Thời gian phản hồi < 30 giây
- Xử lý đồng thời nhiều request
- Cache kết quả tìm kiếm

### 🔒 Bảo mật dữ liệu
- Validation đầu vào nghiêm ngặt
- Encapsulation bảo vệ dữ liệu
- Error handling toàn diện

### 📈 Thống kê và báo cáo
- Dashboard tổng quan
- Thống kê theo vị trí, giá thuê
- Lịch sử tìm kiếm
- Phân tích xu hướng thị trường

## 🧪 Testing

Dự án bao gồm comprehensive test suite:

```bash
# Chạy tất cả tests
python test_system.py

# Test từng component
python -m pytest tests/ -v
```

**Test coverage:**
- ✅ Unit tests cho tất cả models
- ✅ Integration tests cho services
- ✅ Performance tests
- ✅ UI tests cơ bản

## 🤝 Đóng góp

Chúng tôi hoan nghênh mọi đóng góp! Để contribute:

1. Fork repository
2. Tạo feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

### Coding Standards
- Tuân thủ PEP 8
- Docstrings cho tất cả functions/classes
- Type hints khi có thể
- Unit tests cho code mới

## 📝 Changelog

### v1.0.0 (2024-01-11)
- ✨ Phát hành phiên bản đầu tiên
- 🎨 Giao diện GUI hoàn chỉnh
- 🔍 Tính năng tìm kiếm nâng cao
- 👤 Quản lý chủ nhà và căn hộ
- 📊 Dashboard thống kê
- 🧪 Test suite đầy đủ

## 🔮 Roadmap

### v1.1.0 (Q2 2024)
- [ ] 🌐 Web interface với Flask/Django
- [ ] 🗄️ Database integration (SQLite/PostgreSQL)
- [ ] 🔐 User authentication system
- [ ] 📧 Email notifications

### v1.2.0 (Q3 2024)
- [ ] 📱 Mobile responsive design
- [ ] 🗺️ Map integration
- [ ] 💳 Payment integration
- [ ] 📊 Advanced analytics

### v2.0.0 (Q4 2024)
- [ ] 🤖 AI-powered recommendations
- [ ] 📱 Mobile app (React Native)
- [ ] 🔄 Real-time chat
- [ ] 🌍 Multi-language support

## 📄 License

Dự án này được phân phối dưới MIT License. Xem file [LICENSE](LICENSE) để biết thêm chi tiết.

## 👥 Tác giả

- **Đinh Yến Bình** - *Project Lead & Developer* - [GitHub](https://github.com/DYBInh2k5)
  - Email: binh.vd01500@sinhvien.hoasen.edu.vn
  - Sinh viên Đại học Hoa Sen

## 🙏 Acknowledgments

- Cảm ơn tất cả sinh viên và chủ nhà đã đóng góp ý kiến
- Inspired by các platform như Airbnb, Booking.com
- Sử dụng Python và Tkinter framework
- Đặc biệt cảm ơn Đại học Hoa Sen đã tạo điều kiện học tập

## � Liêin hệ

- � Email: binh.vd01500@sinhvien.hoasen.edu.vn
- 🌐 GitHub: https://github.com/DYBInh2k5/Campus-Housing-System
- 🏫 Trường: Đại học Hoa Sen
- 📱 Hỗ trợ: Tạo issue trên GitHub

---

⭐ **Nếu dự án này hữu ích, hãy cho chúng tôi một star!** ⭐