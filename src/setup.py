"""
Setup configuration for Document Converter
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="document-converter",
    version="1.0.0",
    author="Document Converter Team",
    description="A professional DOCX to Markdown converter using Docling",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/document-converter",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=[
        "docling>=1.0.0",
        "python-docx>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "docx2md=src.cli:main",
        ],
    },
)
