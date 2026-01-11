"""
Beautiful UI Design for Campus Housing System
Thiết kế giao diện đẹp mắt cho Hệ thống Tìm kiếm Nhà ở Sinh viên
"""

import os
import time
from datetime import datetime

class Colors:
    """Màu sắc cho terminal"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    
    # Màu chữ
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Màu nền
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    # Màu sáng
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'

class Icons:
    """Biểu tượng Unicode đẹp"""
    HOME = "🏠"
    SEARCH = "🔍"
    USER = "👤"
    OWNER = "🏢"
    STUDENT = "🎓"
    MONEY = "💰"
    LOCATION = "📍"
    BEDROOM = "🛏️"
    AVAILABLE = "✅"
    RENTED = "❌"
    STAR = "⭐"
    HEART = "❤️"
    FIRE = "🔥"
    ROCKET = "🚀"
    CHART = "📊"
    CLOCK = "⏰"
    CHECK = "✓"
    CROSS = "✗"
    ARROW_RIGHT = "→"
    ARROW_LEFT = "←"
    ARROW_UP = "↑"
    ARROW_DOWN = "↓"
    DIAMOND = "💎"
    SPARKLES = "✨"
    TROPHY = "🏆"
    TARGET = "🎯"
    GEAR = "⚙️"
    BELL = "🔔"
    MAIL = "📧"
    PHONE = "📱"
    CALENDAR = "📅"
    FOLDER = "📁"
    DOCUMENT = "📄"
    GRAPH = "📈"
    WARNING = "⚠️"
    INFO = "ℹ️"
    SUCCESS = "🎉"
    ERROR = "❌"

class UIDesign:
    """Lớp thiết kế giao diện đẹp"""
    
    @staticmethod
    def clear_screen():
        """Xóa màn hình"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_gradient_line(width=80, char="═"):
        """In dòng gradient đẹp"""
        colors = [Colors.BRIGHT_BLUE, Colors.BRIGHT_CYAN, Colors.BRIGHT_GREEN, 
                 Colors.BRIGHT_YELLOW, Colors.BRIGHT_MAGENTA]
        line = ""
        for i in range(width):
            color_index = i % len(colors)
            line += colors[color_index] + char
        print(line + Colors.RESET)
    
    @staticmethod
    def print_header(title, subtitle="", width=80):
        """In header đẹp với gradient"""
        UIDesign.clear_screen()
        print()
        UIDesign.print_gradient_line(width)
        
        # Title với màu sắc đẹp
        title_colored = f"{Colors.BOLD}{Colors.BRIGHT_CYAN}{title}{Colors.RESET}"
        title_len = len(title)
        padding = (width - title_len) // 2
        print(" " * padding + title_colored)
        
        if subtitle:
            subtitle_colored = f"{Colors.DIM}{Colors.BRIGHT_WHITE}{subtitle}{Colors.RESET}"
            subtitle_len = len(subtitle)
            padding = (width - subtitle_len) // 2
            print(" " * padding + subtitle_colored)
        
        UIDesign.print_gradient_line(width)
        print()
    
    @staticmethod
    def print_menu_item(number, icon, title, description="", selected=False):
        """In item menu đẹp"""
        if selected:
            bg_color = Colors.BG_BLUE
            text_color = Colors.BRIGHT_WHITE
            prefix = f"{Icons.ARROW_RIGHT} "
        else:
            bg_color = ""
            text_color = Colors.BRIGHT_WHITE
            prefix = "  "
        
        number_str = f"{Colors.BRIGHT_YELLOW}{Colors.BOLD}{number}{Colors.RESET}"
        icon_str = f"{Colors.BRIGHT_GREEN}{icon}{Colors.RESET}"
        title_str = f"{bg_color}{text_color}{Colors.BOLD}{title}{Colors.RESET}"
        
        line = f"{prefix}{number_str}. {icon_str} {title_str}"
        
        if description:
            desc_str = f"{Colors.DIM}{Colors.BRIGHT_BLACK} - {description}{Colors.RESET}"
            line += desc_str
        
        print(line)
    
    @staticmethod
    def print_apartment_card(apartment, index=None):
        """In thẻ căn hộ đẹp"""
        # Header của thẻ
        if index:
            header = f"{Colors.BRIGHT_CYAN}{Colors.BOLD}#{index} {Icons.HOME} {apartment.apartment_id}{Colors.RESET}"
        else:
            header = f"{Colors.BRIGHT_CYAN}{Colors.BOLD}{Icons.HOME} {apartment.apartment_id}{Colors.RESET}"
        
        # Trạng thái
        if apartment.is_available:
            status = f"{Colors.BRIGHT_GREEN}{Icons.AVAILABLE} Còn trống{Colors.RESET}"
        else:
            status = f"{Colors.BRIGHT_RED}{Icons.RENTED} Đã cho thuê{Colors.RESET}"
        
        # Thông tin chi tiết
        location = f"{Colors.BRIGHT_BLUE}{Icons.LOCATION} {apartment.location}{Colors.RESET}"
        bedrooms = f"{Colors.BRIGHT_MAGENTA}{Icons.BEDROOM} {apartment.bedrooms} phòng ngủ{Colors.RESET}"
        rent = f"{Colors.BRIGHT_YELLOW}{Icons.MONEY} {apartment.monthly_rent:,.0f} VND/tháng{Colors.RESET}"
        owner = f"{Colors.BRIGHT_WHITE}{Icons.OWNER} {apartment.owner_name}{Colors.RESET}"
        
        # In thẻ
        print(f"┌─────────────────────────────────────────────────────────────────────────────┐")
        print(f"│ {header:<70} {status} │")
        print(f"├─────────────────────────────────────────────────────────────────────────────┤")
        print(f"│ {location:<85} │")
        print(f"│ {bedrooms:<85} │")
        print(f"│ {rent:<85} │")
        print(f"│ {owner:<85} │")
        print(f"└─────────────────────────────────────────────────────────────────────────────┘")
        print()
    
    @staticmethod
    def print_search_result_header(count, search_time=None):
        """In header kết quả tìm kiếm"""
        if search_time:
            time_str = f"{Colors.DIM}(thời gian: {search_time:.3f}s){Colors.RESET}"
        else:
            time_str = ""
        
        if count > 0:
            result_str = f"{Colors.BRIGHT_GREEN}{Icons.SUCCESS} Tìm thấy {count} căn hộ phù hợp{Colors.RESET}"
        else:
            result_str = f"{Colors.BRIGHT_RED}{Icons.ERROR} Không tìm thấy căn hộ nào{Colors.RESET}"
        
        print(f"\n{Icons.SEARCH} {Colors.BOLD}KẾT QUẢ TÌM KIẾM{Colors.RESET}")
        print("─" * 50)
        print(f"{result_str} {time_str}")
        print()
    
    @staticmethod
    def print_statistics_card(title, value, icon, color=Colors.BRIGHT_WHITE):
        """In thẻ thống kê đẹp"""
        title_str = f"{Colors.BOLD}{color}{title}{Colors.RESET}"
        value_str = f"{Colors.BRIGHT_YELLOW}{Colors.BOLD}{value}{Colors.RESET}"
        icon_str = f"{color}{icon}{Colors.RESET}"
        
        print(f"┌─────────────────────────────────┐")
        print(f"│ {icon_str} {title_str:<25} │")
        print(f"│ {value_str:<30} │")
        print(f"└─────────────────────────────────┘")
    
    @staticmethod
    def print_loading_animation(text="Đang xử lý", duration=2):
        """Hiệu ứng loading đẹp"""
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        end_time = time.time() + duration
        
        while time.time() < end_time:
            for frame in frames:
                print(f"\r{Colors.BRIGHT_CYAN}{frame}{Colors.RESET} {text}...", end="", flush=True)
                time.sleep(0.1)
                if time.time() >= end_time:
                    break
        
        print(f"\r{Colors.BRIGHT_GREEN}{Icons.CHECK}{Colors.RESET} {text} hoàn thành!")
        time.sleep(0.5)
    
    @staticmethod
    def print_success_message(message):
        """In thông báo thành công"""
        print(f"\n{Colors.BRIGHT_GREEN}{Icons.SUCCESS} {message}{Colors.RESET}\n")
    
    @staticmethod
    def print_error_message(message):
        """In thông báo lỗi"""
        print(f"\n{Colors.BRIGHT_RED}{Icons.ERROR} {message}{Colors.RESET}\n")
    
    @staticmethod
    def print_warning_message(message):
        """In thông báo cảnh báo"""
        print(f"\n{Colors.BRIGHT_YELLOW}{Icons.WARNING} {message}{Colors.RESET}\n")
    
    @staticmethod
    def print_info_message(message):
        """In thông báo thông tin"""
        print(f"\n{Colors.BRIGHT_BLUE}{Icons.INFO} {message}{Colors.RESET}\n")
    
    @staticmethod
    def get_styled_input(prompt, icon="", color=Colors.BRIGHT_CYAN):
        """Input với style đẹp"""
        if icon:
            prompt_str = f"{color}{icon} {prompt}{Colors.RESET}: "
        else:
            prompt_str = f"{color}{prompt}{Colors.RESET}: "
        
        return input(prompt_str).strip()
    
    @staticmethod
    def print_welcome_banner():
        """Banner chào mừng đẹp"""
        banner = f"""
{Colors.BRIGHT_CYAN}{Colors.BOLD}
    ╔═══════════════════════════════════════════════════════════════════════════════╗
    ║                                                                               ║
    ║    {Icons.HOME}  HỆ THỐNG TÌM KIẾM NHÀ Ở SINH VIÊN  {Icons.STUDENT}                           ║
    ║                                                                               ║
    ║                        {Icons.SPARKLES} CAMPUS HOUSING SYSTEM {Icons.SPARKLES}                        ║
    ║                                                                               ║
    ║              Kết nối sinh viên với ngôi nhà lý tưởng {Icons.HEART}                    ║
    ║                                                                               ║
    ╚═══════════════════════════════════════════════════════════════════════════════╝
{Colors.RESET}
        """
        print(banner)
        
        # Thông tin thời gian
        current_time = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        print(f"{Colors.DIM}{Icons.CALENDAR} Thời gian: {current_time}{Colors.RESET}")
        print(f"{Colors.DIM}{Icons.GEAR} Phiên bản: 1.0.0{Colors.RESET}")
        print()
    
    @staticmethod
    def print_goodbye_banner():
        """Banner tạm biệt đẹp"""
        banner = f"""
{Colors.BRIGHT_MAGENTA}{Colors.BOLD}
    ╔═══════════════════════════════════════════════════════════════════════════════╗
    ║                                                                               ║
    ║                    {Icons.SUCCESS} CẢM ƠN BẠN ĐÃ SỬ DỤNG HỆ THỐNG! {Icons.SUCCESS}                   ║
    ║                                                                               ║
    ║                        {Icons.HEART} Chúc bạn tìm được nhà ưng ý {Icons.HEART}                       ║
    ║                                                                               ║
    ║                           {Icons.SPARKLES} Hẹn gặp lại! {Icons.SPARKLES}                             ║
    ║                                                                               ║
    ╚═══════════════════════════════════════════════════════════════════════════════╝
{Colors.RESET}
        """
        print(banner)
    
    @staticmethod
    def print_section_divider(title="", icon=""):
        """In đường phân cách đẹp"""
        if title:
            if icon:
                section_title = f"{Colors.BRIGHT_WHITE}{Colors.BOLD}{icon} {title}{Colors.RESET}"
            else:
                section_title = f"{Colors.BRIGHT_WHITE}{Colors.BOLD}{title}{Colors.RESET}"
            
            print(f"\n{'═' * 20} {section_title} {'═' * 20}")
        else:
            UIDesign.print_gradient_line(80, "─")
        print()
    
    @staticmethod
    def print_price_tag(price, highlight=False):
        """In tag giá đẹp"""
        if highlight:
            return f"{Colors.BG_YELLOW}{Colors.BLACK}{Colors.BOLD} {price:,.0f} VND {Colors.RESET}"
        else:
            return f"{Colors.BRIGHT_YELLOW}{Icons.MONEY} {price:,.0f} VND{Colors.RESET}"
    
    @staticmethod
    def print_progress_bar(current, total, width=50):
        """In thanh tiến trình đẹp"""
        percentage = current / total
        filled = int(width * percentage)
        bar = "█" * filled + "░" * (width - filled)
        
        percent_str = f"{percentage * 100:.1f}%"
        print(f"\r{Colors.BRIGHT_CYAN}[{bar}]{Colors.RESET} {percent_str} ({current}/{total})", end="", flush=True)
    
    @staticmethod
    def create_table_header(headers):
        """Tạo header bảng đẹp"""
        header_line = "┌"
        for i, header in enumerate(headers):
            if i == 0:
                header_line += "─" * (len(header) + 2)
            else:
                header_line += "┬" + "─" * (len(header) + 2)
        header_line += "┐"
        
        print(header_line)
        
        content_line = "│"
        for header in headers:
            content_line += f" {Colors.BOLD}{Colors.BRIGHT_WHITE}{header}{Colors.RESET} │"
        
        print(content_line)
        
        separator_line = "├"
        for i, header in enumerate(headers):
            if i == 0:
                separator_line += "─" * (len(header) + 2)
            else:
                separator_line += "┼" + "─" * (len(header) + 2)
        separator_line += "┤"
        
        print(separator_line)