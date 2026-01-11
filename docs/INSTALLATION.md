# 📦 Hướng dẫn Cài đặt Campus Housing System

## 🎯 Yêu cầu hệ thống

### Yêu cầu tối thiểu
- **Python**: 3.8 trở lên
- **RAM**: 512MB trở lên
- **Ổ cứng**: 100MB dung lượng trống
- **Hệ điều hành**: Windows 7+, macOS 10.12+, Linux (Ubuntu 18.04+)

### Yêu cầu khuyến nghị
- **Python**: 3.9 hoặc 3.10
- **RAM**: 2GB trở lên
- **Ổ cứng**: 500MB dung lượng trống
- **Màn hình**: 1024x768 trở lên

## 🚀 Cài đặt nhanh

### Cách 1: Tải từ GitHub (Khuyến nghị)

```bash
# Clone repository
git clone https://github.com/DYBInh2k5/Campus-Housing-System.git

# Di chuyển vào thư mục
cd Campus-Housing-System

# Chạy ứng dụng
python run.py
```

### Cách 2: Tải ZIP

1. Truy cập https://github.com/DYBInh2k5/Campus-Housing-System
2. Click nút "Code" → "Download ZIP"
3. Giải nén file ZIP
4. Mở terminal/command prompt trong thư mục
5. Chạy: `python run.py`

## 🔧 Cài đặt chi tiết

### Bước 1: Kiểm tra Python

```bash
# Kiểm tra version Python
python --version
# hoặc
python3 --version

# Nếu chưa có Python, tải tại: https://python.org
```

### Bước 2: Tải source code

```bash
# Sử dụng Git
git clone https://github.com/DYBInh2k5/Campus-Housing-System.git
cd Campus-Housing-System

# Hoặc tải ZIP và giải nén
```

### Bước 3: Tạo môi trường ảo (Tùy chọn)

```bash
# Tạo virtual environment
python -m venv campus_housing_env

# Kích hoạt virtual environment
# Windows:
campus_housing_env\Scripts\activate
# macOS/Linux:
source campus_housing_env/bin/activate
```

### Bước 4: Cài đặt dependencies (Tùy chọn)

```bash
# Cài đặt các package tùy chọn
pip install -r requirements.txt

# Hoặc cài đặt từng package
pip install flask pillow pytest
```

### Bước 5: Chạy ứng dụng

```bash
# Chạy với script chính
python run.py

# Hoặc chạy trực tiếp GUI
python simple_gui.py

# Hoặc chạy console
python main.py
```

## 🖥️ Các cách chạy ứng dụng

### GUI Desktop (Khuyến nghị)
```bash
python run.py --gui
# hoặc
python simple_gui.py
```

### Console/Terminal
```bash
python run.py --console
# hoặc
python main.py
```

### Demo tính năng
```bash
python run.py --demo
# hoặc
python demo.py
```

### Web Application (Beta)
```bash
# Cần cài Flask trước
pip install flask

python run.py --web
# hoặc
python web_app.py
```

### Chạy Tests
```bash
python run.py --test
# hoặc
python test_system.py
```

## 🐛 Xử lý sự cố

### Lỗi "python không được nhận dạng"

**Windows:**
```bash
# Thử với py
py run.py

# Hoặc thêm Python vào PATH
# Control Panel → System → Advanced → Environment Variables
# Thêm đường dẫn Python vào PATH
```

**macOS/Linux:**
```bash
# Thử với python3
python3 run.py

# Hoặc cài đặt Python
# macOS: brew install python
# Ubuntu: sudo apt install python3
```

### Lỗi "tkinter không tìm thấy"

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**CentOS/RHEL:**
```bash
sudo yum install tkinter
# hoặc
sudo dnf install python3-tkinter
```

**macOS:**
```bash
# Tkinter thường có sẵn với Python từ python.org
# Nếu dùng Homebrew:
brew install python-tk
```

### Lỗi "Module not found"

```bash
# Đảm bảo đang ở đúng thư mục
cd Campus-Housing-System

# Kiểm tra cấu trúc thư mục
ls -la  # Linux/macOS
dir     # Windows

# Chạy với Python path
python -m simple_gui
```

### Lỗi encoding trên Windows

```bash
# Đặt encoding UTF-8
set PYTHONIOENCODING=utf-8
python run.py
```

### Ứng dụng chạy chậm

1. **Đóng các ứng dụng khác** để giải phóng RAM
2. **Cập nhật Python** lên version mới nhất
3. **Chạy từ SSD** thay vì HDD nếu có thể
4. **Tăng RAM** nếu máy có ít hơn 4GB

## 📱 Cài đặt trên các hệ điều hành

### Windows 10/11

1. **Cài đặt Python:**
   - Tải từ https://python.org
   - Chọn "Add Python to PATH" khi cài đặt

2. **Tải source code:**
   - Sử dụng Git for Windows hoặc tải ZIP

3. **Chạy:**
   ```cmd
   cd Campus-Housing-System
   python run.py
   ```

### macOS

1. **Cài đặt Python:**
   ```bash
   # Sử dụng Homebrew (khuyến nghị)
   brew install python
   
   # Hoặc tải từ python.org
   ```

2. **Tải và chạy:**
   ```bash
   git clone https://github.com/DYBInh2k5/Campus-Housing-System.git
   cd Campus-Housing-System
   python3 run.py
   ```

### Ubuntu/Linux

1. **Cài đặt Python và dependencies:**
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-tk git
   ```

2. **Tải và chạy:**
   ```bash
   git clone https://github.com/DYBInh2k5/Campus-Housing-System.git
   cd Campus-Housing-System
   python3 run.py
   ```

## 🔧 Cấu hình nâng cao

### Tùy chỉnh cài đặt

Tạo file `config.py`:
```python
# Cấu hình ứng dụng
WINDOW_SIZE = "1400x900"
THEME = "modern"
LANGUAGE = "vi"
MAX_SEARCH_RESULTS = 100
```

### Cài đặt như service (Linux)

```bash
# Tạo service file
sudo nano /etc/systemd/system/campus-housing.service

# Nội dung:
[Unit]
Description=Campus Housing System
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/path/to/Campus-Housing-System
ExecStart=/usr/bin/python3 web_app.py
Restart=always

[Install]
WantedBy=multi-user.target

# Kích hoạt service
sudo systemctl enable campus-housing
sudo systemctl start campus-housing
```

## 📞 Hỗ trợ

Nếu gặp vấn đề trong quá trình cài đặt:

1. **Kiểm tra Issues:** https://github.com/DYBInh2k5/Campus-Housing-System/issues
2. **Tạo Issue mới** với thông tin chi tiết
3. **Email:** binh.vd01500@sinhvien.hoasen.edu.vn

### Thông tin cần cung cấp khi báo lỗi:
- Hệ điều hành và version
- Python version
- Thông báo lỗi đầy đủ
- Các bước đã thực hiện

---

🎉 **Chúc bạn cài đặt thành công!**