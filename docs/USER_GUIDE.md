# 📖 Hướng dẫn Sử dụng Campus Housing System

## 🎯 Tổng quan

Campus Housing System là hệ thống giúp sinh viên tìm kiếm nhà ở và chủ nhà quản lý căn hộ cho thuê. Hệ thống có giao diện đồ họa thân thiện và nhiều tính năng hữu ích.

## 🚀 Khởi động ứng dụng

### Cách 1: Sử dụng script chính
```bash
python run.py
```

### Cách 2: Chạy trực tiếp GUI
```bash
python simple_gui.py
```

## 🏠 Giao diện chính

Khi khởi động, bạn sẽ thấy cửa sổ chính với:
- **Tiêu đề**: "HỆ THỐNG TÌM KIẾM NHÀ Ở SINH VIÊN"
- **3 tab chính**: Trang chủ, Tìm kiếm, Quản lý

## 📋 Tab 1: Trang chủ

### Thống kê tổng quan
Hiển thị thông tin nhanh về hệ thống:
- **Tổng số căn hộ**: Số lượng căn hộ trong hệ thống
- **Căn hộ còn trống**: Số căn hộ có thể thuê
- **Căn hộ đã thuê**: Số căn hộ đã có người thuê
- **Tổng số chủ nhà**: Số lượng chủ nhà đã đăng ký

### Danh sách căn hộ mới nhất
Bảng hiển thị các căn hộ còn trống với thông tin:
- **ID**: Mã căn hộ
- **Vị trí**: Địa chỉ căn hộ
- **Phòng**: Số phòng ngủ
- **Giá thuê**: Giá thuê hàng tháng
- **Trạng thái**: Còn trống/Đã thuê

## 🔍 Tab 2: Tìm kiếm

### Form tìm kiếm nâng cao

#### Các trường tìm kiếm:
1. **Giá thuê tối đa (VND)**
   - Nhập số tiền tối đa bạn muốn trả
   - Ví dụ: 6000000 (6 triệu VND)
   - Để trống nếu không giới hạn

2. **Số phòng ngủ tối thiểu**
   - Chọn từ dropdown: 1, 2, 3, 4+
   - Để trống nếu không yêu cầu

3. **Vị trí**
   - Nhập tên quận, đường, hoặc từ khóa
   - Ví dụ: "Quận 1", "ĐH Kinh tế", "Bình Thạnh"
   - Hỗ trợ tìm kiếm mờ

#### Nút tìm kiếm:
- **🔍 Tìm kiếm**: Thực hiện tìm kiếm với tiêu chí đã nhập

### Tìm kiếm nhanh

Các nút tìm kiếm sẵn có:
- **🔥 Rẻ nhất**: Top 10 căn hộ giá rẻ nhất
- **💎 Đắt nhất**: Top 10 căn hộ giá cao nhất  
- **🏠 1 phòng**: Tất cả căn hộ 1 phòng ngủ
- **🏠 2 phòng**: Tất cả căn hộ 2 phòng ngủ

### Kết quả tìm kiếm

Bảng hiển thị kết quả với các cột:
- **ID**: Mã căn hộ
- **Vị trí**: Địa chỉ đầy đủ
- **Phòng**: Số phòng ngủ
- **Giá thuê**: Giá thuê/tháng (VND)
- **Chủ nhà**: Tên chủ nhà
- **Trạng thái**: ✅ Còn trống / ❌ Đã thuê

Thông tin bổ sung:
- Số lượng kết quả tìm thấy
- Thời gian tìm kiếm (giây)

## 👤 Tab 3: Quản lý

### Thêm chủ nhà mới

#### Form đăng ký chủ nhà:
1. **Mã chủ nhà**: Mã định danh duy nhất (ví dụ: O001)
2. **Tên**: Họ tên đầy đủ
3. **Email**: Địa chỉ email liên hệ
4. **Điện thoại**: Số điện thoại liên hệ

#### Cách thực hiện:
1. Điền đầy đủ thông tin vào form
2. Click nút **➕ Thêm chủ nhà**
3. Hệ thống sẽ thông báo thành công hoặc lỗi
4. Form sẽ được xóa sạch sau khi thêm thành công

### Thêm căn hộ mới

#### Form thêm căn hộ:
1. **Mã căn hộ**: Mã định danh duy nhất (ví dụ: A001)
2. **Vị trí**: Địa chỉ chi tiết của căn hộ
3. **Số phòng ngủ**: Số phòng ngủ (1, 2, 3, ...)
4. **Giá thuê (VND)**: Giá thuê hàng tháng
5. **Mã chủ nhà**: Mã của chủ nhà sở hữu (phải đã đăng ký)

#### Cách thực hiện:
1. Đảm bảo chủ nhà đã được đăng ký trước
2. Điền đầy đủ thông tin căn hộ
3. Click nút **🏠 Thêm căn hộ**
4. Hệ thống sẽ validate dữ liệu và thông báo kết quả

## 💡 Mẹo sử dụng

### Tìm kiếm hiệu quả

1. **Tìm kiếm theo giá**:
   - Nhập giá tối đa để lọc theo ngân sách
   - Sử dụng nút "Rẻ nhất" để xem các lựa chọn tiết kiệm

2. **Tìm kiếm theo vị trí**:
   - Nhập tên quận: "Quận 1", "Quận 7"
   - Nhập tên trường: "ĐH Kinh tế", "ĐH Bách khoa"
   - Nhập từ khóa: "gần trường", "trung tâm"

3. **Tìm kiếm kết hợp**:
   - Kết hợp nhiều tiêu chí để tìm chính xác hơn
   - Ví dụ: Giá < 6 triệu + Quận 1 + 2 phòng

### Quản lý dữ liệu

1. **Đặt tên mã**:
   - Mã chủ nhà: O001, O002, O003...
   - Mã căn hộ: A001, A002, A003...
   - Sử dụng quy tắc nhất quán

2. **Nhập địa chỉ**:
   - Ghi rõ quận, đường, số nhà
   - Thêm thông tin gần trường đại học nếu có
   - Ví dụ: "Quận 1, TP.HCM - Gần ĐH Kinh tế"

3. **Kiểm tra dữ liệu**:
   - Đảm bảo giá thuê là số hợp lệ
   - Số phòng ngủ phải > 0
   - Email đúng định dạng

## ⚠️ Xử lý lỗi thường gặp

### Lỗi khi thêm chủ nhà
- **"Chủ nhà đã tồn tại"**: Mã chủ nhà đã được sử dụng
- **Giải pháp**: Sử dụng mã khác (O004, O005...)

### Lỗi khi thêm căn hộ
- **"Không tìm thấy chủ nhà"**: Mã chủ nhà chưa được đăng ký
- **Giải pháp**: Đăng ký chủ nhà trước hoặc kiểm tra mã

- **"Căn hộ đã tồn tại"**: Mã căn hộ đã được sử dụng
- **Giải pháp**: Sử dụng mã khác

- **"Dữ liệu không hợp lệ"**: Lỗi định dạng số
- **Giải pháp**: Kiểm tra số phòng và giá thuê

### Lỗi tìm kiếm
- **"Dữ liệu nhập không hợp lệ"**: Giá thuê hoặc số phòng không đúng
- **Giải pháp**: Nhập số hợp lệ hoặc để trống

## 🎯 Các tình huống sử dụng

### Sinh viên tìm nhà
1. Mở tab **Tìm kiếm**
2. Nhập ngân sách tối đa
3. Chọn số phòng mong muốn
4. Nhập khu vực gần trường
5. Click **Tìm kiếm**
6. Xem kết quả và chọn căn hộ phù hợp

### Chủ nhà đăng tin
1. Mở tab **Quản lý**
2. Đăng ký thông tin chủ nhà (nếu chưa có)
3. Thêm thông tin căn hộ
4. Căn hộ sẽ xuất hiện trong kết quả tìm kiếm

### Xem thống kê
1. Mở tab **Trang chủ**
2. Xem thống kê tổng quan
3. Duyệt danh sách căn hộ mới nhất

## 🔄 Cập nhật dữ liệu

Dữ liệu được cập nhật realtime:
- Khi thêm căn hộ mới, nó sẽ xuất hiện ngay trong tìm kiếm
- Thống kê được cập nhật tự động
- Không cần restart ứng dụng

## 📊 Hiểu kết quả tìm kiếm

### Thông tin hiển thị
- **Thời gian tìm kiếm**: Thường < 0.1 giây
- **Số kết quả**: Số căn hộ phù hợp
- **Sắp xếp**: Theo thứ tự thêm vào hệ thống

### Trạng thái căn hộ
- **✅ Còn trống**: Có thể liên hệ thuê
- **❌ Đã thuê**: Không còn available

## 🎨 Giao diện

### Màu sắc
- **Xanh dương**: Nút chính, tiêu đề
- **Xanh lá**: Nút thành công, trạng thái tích cực
- **Đỏ**: Nút nhanh, cảnh báo
- **Tím**: Nút phụ

### Biểu tượng
- 🏠: Căn hộ, trang chủ
- 🔍: Tìm kiếm
- 👤: Quản lý, chủ nhà
- ➕: Thêm mới
- 🔥: Rẻ nhất
- 💎: Đắt nhất

## 📞 Hỗ trợ

Nếu cần hỗ trợ:
1. Đọc lại hướng dẫn này
2. Kiểm tra phần xử lý lỗi
3. Liên hệ: binh.vd01500@sinhvien.hoasen.edu.vn
4. Tạo issue trên GitHub

---

🎉 **Chúc bạn sử dụng hiệu quả Campus Housing System!**