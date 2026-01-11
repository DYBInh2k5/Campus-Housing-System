# 🤝 Contributing to Campus Housing System

Cảm ơn bạn đã quan tâm đến việc đóng góp cho Campus Housing System! Chúng tôi hoan nghênh mọi đóng góp từ cộng đồng.

## 📋 Mục lục

- [Code of Conduct](#code-of-conduct)
- [Cách đóng góp](#cách-đóng-góp)
- [Báo cáo lỗi](#báo-cáo-lỗi)
- [Đề xuất tính năng](#đề-xuất-tính-năng)
- [Pull Requests](#pull-requests)
- [Coding Standards](#coding-standards)
- [Testing](#testing)

## 📜 Code of Conduct

Dự án này tuân thủ [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). Bằng cách tham gia, bạn đồng ý tuân theo các quy tắc này.

## 🚀 Cách đóng góp

### 1. Fork Repository
```bash
# Fork repository trên GitHub, sau đó clone về máy
git clone https://github.com/yourusername/campus-housing-system.git
cd campus-housing-system
```

### 2. Tạo Branch mới
```bash
# Tạo branch cho feature/bugfix
git checkout -b feature/amazing-feature
# hoặc
git checkout -b bugfix/fix-search-issue
```

### 3. Thực hiện thay đổi
- Viết code theo coding standards
- Thêm tests cho code mới
- Cập nhật documentation nếu cần

### 4. Commit và Push
```bash
git add .
git commit -m "feat: add amazing new feature"
git push origin feature/amazing-feature
```

### 5. Tạo Pull Request
- Mở Pull Request trên GitHub
- Mô tả chi tiết thay đổi
- Link đến issues liên quan

## 🐛 Báo cáo lỗi

Khi báo cáo lỗi, vui lòng bao gồm:

### Thông tin cần thiết
- **Mô tả lỗi**: Mô tả ngắn gọn về lỗi
- **Các bước tái tạo**: Liệt kê chi tiết các bước
- **Kết quả mong đợi**: Điều bạn mong đợi sẽ xảy ra
- **Kết quả thực tế**: Điều thực sự xảy ra
- **Screenshots**: Nếu có thể, đính kèm ảnh chụp màn hình
- **Môi trường**:
  - OS: [e.g. Windows 10, macOS 12.0, Ubuntu 20.04]
  - Python version: [e.g. 3.9.0]
  - Tkinter version: [nếu biết]

### Template báo cáo lỗi
```markdown
**Mô tả lỗi**
Mô tả ngắn gọn về lỗi.

**Các bước tái tạo**
1. Mở ứng dụng
2. Click vào '...'
3. Nhập '...'
4. Thấy lỗi

**Kết quả mong đợi**
Mô tả điều bạn mong đợi.

**Kết quả thực tế**
Mô tả điều thực sự xảy ra.

**Screenshots**
Nếu có, đính kèm screenshots.

**Môi trường:**
- OS: [e.g. Windows 10]
- Python: [e.g. 3.9.0]
- Version: [e.g. 1.0.0]
```

## 💡 Đề xuất tính năng

Chúng tôi hoan nghênh các đề xuất tính năng mới! Khi đề xuất:

### Thông tin cần có
- **Mô tả tính năng**: Mô tả chi tiết tính năng
- **Lý do**: Tại sao tính năng này hữu ích?
- **Giải pháp đề xuất**: Bạn muốn nó hoạt động như thế nào?
- **Giải pháp thay thế**: Có cách nào khác không?
- **Thông tin bổ sung**: Context, screenshots, etc.

### Template đề xuất tính năng
```markdown
**Mô tả tính năng**
Mô tả ngắn gọn về tính năng bạn muốn.

**Lý do**
Tại sao tính năng này sẽ hữu ích cho dự án?

**Giải pháp đề xuất**
Mô tả chi tiết cách bạn muốn tính năng hoạt động.

**Giải pháp thay thế**
Mô tả các giải pháp thay thế bạn đã xem xét.

**Thông tin bổ sung**
Thêm context, screenshots, hoặc thông tin khác.
```

## 🔄 Pull Requests

### Quy trình PR
1. **Fork** repository
2. **Tạo branch** từ `main`
3. **Thực hiện thay đổi** với tests
4. **Đảm bảo tests pass**
5. **Cập nhật documentation**
6. **Tạo PR** với mô tả chi tiết

### PR Checklist
- [ ] Code tuân thủ coding standards
- [ ] Tests được thêm/cập nhật
- [ ] Documentation được cập nhật
- [ ] Commit messages rõ ràng
- [ ] PR description chi tiết
- [ ] Link đến issues liên quan

### PR Template
```markdown
## Mô tả
Mô tả ngắn gọn về thay đổi.

## Loại thay đổi
- [ ] Bug fix (non-breaking change)
- [ ] New feature (non-breaking change)
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] New tests added
- [ ] Manual testing completed

## Screenshots (nếu có)
Đính kèm screenshots nếu có thay đổi UI.

## Checklist
- [ ] Code tuân thủ style guidelines
- [ ] Self-review completed
- [ ] Comments added cho complex code
- [ ] Documentation updated
```

## 📝 Coding Standards

### Python Style Guide
- Tuân thủ **PEP 8**
- Sử dụng **4 spaces** cho indentation
- Line length tối đa **88 characters**
- Sử dụng **type hints** khi có thể

### Naming Conventions
```python
# Classes: PascalCase
class ApartmentService:
    pass

# Functions/Variables: snake_case
def search_apartments():
    max_rent = 1000000

# Constants: UPPER_SNAKE_CASE
MAX_SEARCH_RESULTS = 100

# Private attributes: leading underscore
class Apartment:
    def __init__(self):
        self._private_attr = "value"
        self.__very_private = "value"
```

### Documentation
```python
def search_apartments(max_rent: float = None, location: str = None) -> List[Apartment]:
    """
    Tìm kiếm căn hộ theo tiêu chí.
    
    Args:
        max_rent (float, optional): Giá thuê tối đa. Defaults to None.
        location (str, optional): Vị trí tìm kiếm. Defaults to None.
    
    Returns:
        List[Apartment]: Danh sách căn hộ phù hợp.
    
    Raises:
        ValueError: Khi tham số không hợp lệ.
    """
    pass
```

### Error Handling
```python
# Good
try:
    apartment = self.apartment_service.add_apartment(data)
    return apartment
except ValueError as e:
    logger.error(f"Invalid apartment data: {e}")
    raise
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    raise
```

## 🧪 Testing

### Chạy Tests
```bash
# Chạy tất cả tests
python test_system.py

# Chạy với pytest (nếu có)
pytest tests/ -v

# Chạy với coverage
pytest --cov=models --cov=services tests/
```

### Viết Tests
```python
import unittest
from models.apartment import Apartment

class TestApartment(unittest.TestCase):
    def setUp(self):
        """Thiết lập test data."""
        self.apartment = Apartment("A001", "Quận 1", 2, 5000000, "Owner")
    
    def test_apartment_creation(self):
        """Test tạo căn hộ."""
        self.assertEqual(self.apartment.apartment_id, "A001")
        self.assertEqual(self.apartment.bedrooms, 2)
    
    def test_rent_validation(self):
        """Test validation giá thuê."""
        with self.assertRaises(ValueError):
            self.apartment.monthly_rent = -1000000
```

### Test Coverage
- Aim for **80%+ coverage**
- Test cả **happy path** và **edge cases**
- Mock external dependencies
- Test error conditions

## 🏷️ Commit Messages

Sử dụng [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

### Types
- `feat`: Tính năng mới
- `fix`: Sửa lỗi
- `docs`: Cập nhật documentation
- `style`: Thay đổi formatting, không ảnh hưởng logic
- `refactor`: Refactor code
- `test`: Thêm/sửa tests
- `chore`: Maintenance tasks

### Examples
```
feat(search): add location-based filtering

fix(gui): resolve window resize issue

docs(readme): update installation instructions

test(apartment): add validation tests
```

## 🎯 Development Setup

### Local Development
```bash
# Clone repository
git clone https://github.com/yourusername/campus-housing-system.git
cd campus-housing-system

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install development dependencies
pip install -r requirements.txt

# Run tests
python test_system.py

# Run application
python simple_gui.py
```

### Code Quality Tools
```bash
# Format code
black .

# Lint code
flake8 .

# Type checking (if using mypy)
mypy models/ services/
```

## 📞 Liên hệ

Nếu có câu hỏi về contributing:

- 📧 Email: dev@campushousing.com
- 💬 GitHub Discussions
- 🐛 GitHub Issues

## 🙏 Cảm ơn

Cảm ơn tất cả contributors đã giúp làm cho Campus Housing System tốt hơn!

---

Happy coding! 🚀