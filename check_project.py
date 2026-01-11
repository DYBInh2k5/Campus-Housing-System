#!/usr/bin/env python3
"""
Script kiểm tra tính đầy đủ của dự án Campus Housing System
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description=""):
    """Kiểm tra file có tồn tại không"""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print(f"✅ {filepath:<30} ({size:,} bytes) {description}")
        return True
    else:
        print(f"❌ {filepath:<30} - MISSING!")
        return False

def check_directory_exists(dirpath, description=""):
    """Kiểm tra thư mục có tồn tại không"""
    if os.path.exists(dirpath) and os.path.isdir(dirpath):
        files_count = len(os.listdir(dirpath))
        print(f"✅ {dirpath:<25} ({files_count} files) {description}")
        return True
    else:
        print(f"❌ {dirpath:<25} - MISSING!")
        return False

def main():
    """Kiểm tra tính đầy đủ của dự án"""
    print("🔍 KIỂM TRA DỰ ÁN CAMPUS HOUSING SYSTEM")
    print("=" * 60)
    
    # Kiểm tra các file chính
    print("\n📄 CÁC FILE CHÍNH:")
    main_files = [
        ("README.md", "Tài liệu chính"),
        ("run.py", "Script khởi chạy chính"),
        ("simple_gui.py", "GUI chính (khuyến nghị)"),
        ("main.py", "Console application"),
        ("demo.py", "Demo tính năng"),
        ("test_system.py", "Test suite"),
        ("__init__.py", "Package initialization"),
    ]
    
    main_files_ok = 0
    for filepath, desc in main_files:
        if check_file_exists(filepath, desc):
            main_files_ok += 1
    
    # Kiểm tra các file cấu hình
    print("\n⚙️ CÁC FILE CẤU HÌNH:")
    config_files = [
        ("requirements.txt", "Dependencies"),
        ("setup.py", "Package setup"),
        (".gitignore", "Git ignore rules"),
        ("LICENSE", "MIT License"),
        ("CONTRIBUTING.md", "Contribution guidelines"),
        ("CHANGELOG.md", "Version history"),
    ]
    
    config_files_ok = 0
    for filepath, desc in config_files:
        if check_file_exists(filepath, desc):
            config_files_ok += 1
    
    # Kiểm tra thư mục
    print("\n📁 CÁC THỦ MỤC:")
    directories = [
        ("models/", "Data models"),
        ("services/", "Business logic"),
        ("ui/", "UI components"),
        ("docs/", "Documentation"),
    ]
    
    directories_ok = 0
    for dirpath, desc in directories:
        if check_directory_exists(dirpath, desc):
            directories_ok += 1
    
    # Kiểm tra files trong models/
    print("\n🏗️ MODELS:")
    model_files = [
        ("models/apartment.py", "Apartment model"),
        ("models/student.py", "Student model"),
        ("models/owner.py", "Owner model"),
    ]
    
    model_files_ok = 0
    for filepath, desc in model_files:
        if check_file_exists(filepath, desc):
            model_files_ok += 1
    
    # Kiểm tra files trong services/
    print("\n🔧 SERVICES:")
    service_files = [
        ("services/apartment_service.py", "Apartment management"),
        ("services/search_service.py", "Search functionality"),
    ]
    
    service_files_ok = 0
    for filepath, desc in service_files:
        if check_file_exists(filepath, desc):
            service_files_ok += 1
    
    # Kiểm tra documentation
    print("\n📚 DOCUMENTATION:")
    doc_files = [
        ("docs/INSTALLATION.md", "Installation guide"),
        ("docs/USER_GUIDE.md", "User manual"),
        ("PROJECT_SUMMARY.md", "Project summary"),
    ]
    
    doc_files_ok = 0
    for filepath, desc in doc_files:
        if check_file_exists(filepath, desc):
            doc_files_ok += 1
    
    # Kiểm tra các file tùy chọn
    print("\n🎨 CÁC FILE TÙY CHỌN:")
    optional_files = [
        ("gui_app.py", "Advanced GUI"),
        ("web_app.py", "Web application"),
        ("main_beautiful.py", "Beautiful console"),
        ("ui/design.py", "UI design components"),
    ]
    
    optional_files_ok = 0
    for filepath, desc in optional_files:
        if check_file_exists(filepath, desc):
            optional_files_ok += 1
    
    # Tổng kết
    print("\n" + "=" * 60)
    print("📊 TỔNG KẾT:")
    print(f"✅ Files chính: {main_files_ok}/{len(main_files)}")
    print(f"✅ Files cấu hình: {config_files_ok}/{len(config_files)}")
    print(f"✅ Thư mục: {directories_ok}/{len(directories)}")
    print(f"✅ Models: {model_files_ok}/{len(model_files)}")
    print(f"✅ Services: {service_files_ok}/{len(service_files)}")
    print(f"✅ Documentation: {doc_files_ok}/{len(doc_files)}")
    print(f"✅ Files tùy chọn: {optional_files_ok}/{len(optional_files)}")
    
    total_required = len(main_files) + len(config_files) + len(directories) + len(model_files) + len(service_files) + len(doc_files)
    total_ok = main_files_ok + config_files_ok + directories_ok + model_files_ok + service_files_ok + doc_files_ok
    
    print(f"\n🎯 TỔNG CỘNG: {total_ok}/{total_required} files/folders cần thiết")
    print(f"🎨 Bonus: {optional_files_ok}/{len(optional_files)} files tùy chọn")
    
    # Kiểm tra Python syntax
    print("\n🐍 KIỂM TRA PYTHON SYNTAX:")
    python_files = [
        "run.py", "simple_gui.py", "main.py", "demo.py", "test_system.py",
        "models/apartment.py", "models/student.py", "models/owner.py",
        "services/apartment_service.py", "services/search_service.py"
    ]
    
    syntax_ok = 0
    for py_file in python_files:
        if os.path.exists(py_file):
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    compile(f.read(), py_file, 'exec')
                print(f"✅ {py_file:<30} - Syntax OK")
                syntax_ok += 1
            except SyntaxError as e:
                print(f"❌ {py_file:<30} - Syntax Error: {e}")
            except Exception as e:
                print(f"⚠️  {py_file:<30} - Warning: {e}")
    
    print(f"\n🐍 Python syntax: {syntax_ok}/{len(python_files)} files OK")
    
    # Kết luận
    print("\n" + "=" * 60)
    if total_ok == total_required and syntax_ok == len(python_files):
        print("🎉 DỰ ÁN HOÀN THIỆN - SẴN SÀNG ĐƯAA LÊN GITHUB!")
        print("📋 Các bước tiếp theo:")
        print("   1. git init")
        print("   2. git add .")
        print("   3. git commit -m 'Initial commit: Campus Housing System v1.0.0'")
        print("   4. git remote add origin https://github.com/DYBInh2k5/Campus-Housing-System.git")
        print("   5. git push -u origin main")
        return True
    else:
        print("⚠️  DỰ ÁN CHƯA HOÀN THIỆN - CẦN KIỂM TRA LẠI!")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)