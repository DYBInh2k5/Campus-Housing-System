"""
Campus Housing System - Hệ thống Tìm kiếm Nhà ở Sinh viên

A comprehensive housing search and management system for students,
built with Python and modern GUI frameworks.

Author: Đinh Yến Bình
Email: binh.vd01500@sinhvien.hoasen.edu.vn
Version: 1.0.0
License: MIT
"""

__version__ = "1.0.0"
__author__ = "Đinh Yến Bình"
__email__ = "binh.vd01500@sinhvien.hoasen.edu.vn"
__license__ = "MIT"
__description__ = "Hệ thống Tìm kiếm Nhà ở Sinh viên"

# Import main classes for easy access
from models.apartment import Apartment
from models.student import Student
from models.owner import Owner
from services.apartment_service import ApartmentService
from services.search_service import SearchService

__all__ = [
    "Apartment",
    "Student", 
    "Owner",
    "ApartmentService",
    "SearchService",
    "__version__",
    "__author__",
    "__email__",
    "__license__",
    "__description__"
]