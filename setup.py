"""
Setup script for Campus Housing System
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="campus-housing-system",
    version="1.0.0",
    author="Đinh Yến Bình",
    author_email="binh.vd01500@sinhvien.hoasen.edu.vn",
    description="Hệ thống Tìm kiếm Nhà ở Sinh viên - Campus Housing System",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/DYBInh2k5/Campus-Housing-System",
    project_urls={
        "Bug Tracker": "https://github.com/DYBInh2k5/Campus-Housing-System/issues",
        "Documentation": "https://github.com/DYBInh2k5/Campus-Housing-System#readme",
        "Source Code": "https://github.com/DYBInh2k5/Campus-Housing-System",
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Office/Business :: Financial :: Investment",
        "Topic :: Home Automation",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Natural Language :: Vietnamese",
        "Environment :: X11 Applications :: Qt",
        "Environment :: Win32 (MS Windows)",
        "Environment :: MacOS X",
    ],
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "web": ["flask>=2.0.0"],
        "dev": [
            "pytest>=6.0.0",
            "pytest-cov>=2.0.0",
            "black>=21.0.0",
            "flake8>=3.8.0",
        ],
        "docs": ["sphinx>=4.0.0"],
    },
    entry_points={
        "console_scripts": [
            "campus-housing=simple_gui:main",
            "campus-housing-console=main:main",
            "campus-housing-demo=demo:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords=[
        "housing",
        "student",
        "apartment",
        "rental",
        "search",
        "gui",
        "tkinter",
        "python",
        "oop",
        "education",
        "vietnam",
        "campus",
    ],
)