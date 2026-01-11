#!/usr/bin/env python3
"""
Campus Housing System - Main Runner
Điểm khởi chạy chính cho hệ thống
"""

import sys
import os
import argparse
from pathlib import Path

# Add current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def main():
    """Main entry point with command line arguments"""
    parser = argparse.ArgumentParser(
        description="🏠 Campus Housing System - Hệ thống Tìm kiếm Nhà ở Sinh viên",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py                    # Chạy GUI (mặc định)
  python run.py --gui              # Chạy GUI
  python run.py --console          # Chạy console
  python run.py --demo             # Chạy demo
  python run.py --test             # Chạy tests
  python run.py --web              # Chạy web app (beta)
        """
    )
    
    parser.add_argument(
        "--gui", 
        action="store_true", 
        help="Chạy giao diện đồ họa (mặc định)"
    )
    
    parser.add_argument(
        "--console", 
        action="store_true", 
        help="Chạy giao diện console"
    )
    
    parser.add_argument(
        "--demo", 
        action="store_true", 
        help="Chạy demo tính năng"
    )
    
    parser.add_argument(
        "--test", 
        action="store_true", 
        help="Chạy test suite"
    )
    
    parser.add_argument(
        "--web", 
        action="store_true", 
        help="Chạy web application (beta)"
    )
    
    parser.add_argument(
        "--version", 
        action="version", 
        version="Campus Housing System v1.0.0"
    )
    
    args = parser.parse_args()
    
    # Determine which mode to run
    if args.console:
        print("🖥️  Khởi động giao diện console...")
        from main import main as console_main
        console_main()
        
    elif args.demo:
        print("🎬 Khởi động demo...")
        from demo import main as demo_main
        demo_main()
        
    elif args.test:
        print("🧪 Chạy test suite...")
        from test_system import run_all_tests
        run_all_tests()
        
    elif args.web:
        print("🌐 Khởi động web application...")
        try:
            from web_app import app
            print("Web server đang chạy tại: http://localhost:5000")
            app.run(debug=True, host='0.0.0.0', port=5000)
        except ImportError:
            print("❌ Lỗi: Flask chưa được cài đặt. Chạy: pip install flask")
            sys.exit(1)
            
    else:
        # Default: GUI mode
        print("🖥️  Khởi động giao diện đồ họa...")
        try:
            from simple_gui import main as gui_main
            gui_main()
        except ImportError as e:
            print(f"❌ Lỗi import: {e}")
            print("Đang thử chạy GUI nâng cao...")
            try:
                from gui_app import main as advanced_gui_main
                advanced_gui_main()
            except ImportError:
                print("❌ Không thể khởi động GUI. Chuyển sang console mode...")
                from main import main as console_main
                console_main()

def check_requirements():
    """Kiểm tra các yêu cầu hệ thống"""
    print("🔍 Kiểm tra yêu cầu hệ thống...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Yêu cầu Python 3.8 trở lên")
        sys.exit(1)
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    
    # Check tkinter
    try:
        import tkinter
        print("✅ Tkinter có sẵn")
    except ImportError:
        print("⚠️  Tkinter không có sẵn - GUI sẽ không hoạt động")
    
    # Check optional dependencies
    optional_deps = {
        'flask': 'Web application',
        'pillow': 'Image processing',
        'pytest': 'Testing framework'
    }
    
    for dep, desc in optional_deps.items():
        try:
            __import__(dep)
            print(f"✅ {dep} - {desc}")
        except ImportError:
            print(f"⚠️  {dep} không có sẵn - {desc} sẽ không hoạt động")
    
    print("🚀 Hệ thống sẵn sàng!")
    print()

if __name__ == "__main__":
    print("🏠 Campus Housing System v1.0.0")
    print("=" * 50)
    
    # Check system requirements
    check_requirements()
    
    # Run main application
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Tạm biệt!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Lỗi không mong muốn: {e}")
        print("Vui lòng báo cáo lỗi tại: https://github.com/DYBInh2k5/Campus-Housing-System/issues")
        sys.exit(1)