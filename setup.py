#!/usr/bin/env python3
"""
Setup script for Hydra AI Assistant
"""

from setuptools import setup, find_packages
import os

# Read README for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="hydra-ai-assistant",
    version="1.0.0",
    author="OpenHands AI",
    author_email="openhands@all-hands.dev",
    description="A comprehensive Python AI assistant for mobile device task automation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/openhands/hydra-ai-assistant",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Systems Administration",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "asyncio",
        "requests>=2.31.0",
        "psutil>=5.9.0",
        "fastapi>=0.100.0",
        "uvicorn>=0.23.0",
        "pydantic>=2.0.0",
    ],
    extras_require={
        "full": requirements,
        "voice": [
            "speechrecognition>=3.10.0",
            "pyttsx3>=2.90",
        ],
        "vision": [
            "opencv-python>=4.8.0",
            "pillow>=10.0.0",
            "numpy>=1.24.0",
        ],
        "ai": [
            "openai>=1.0.0",
        ],
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "hydra-assistant=hydra_ai_assistant:main",
            "hydra-demo=hydra_demo:main",
            "hydra-api=hydra_mobile_interface:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.md", "*.txt"],
    },
    keywords="ai assistant mobile automation voice recognition task management",
    project_urls={
        "Bug Reports": "https://github.com/openhands/hydra-ai-assistant/issues",
        "Source": "https://github.com/openhands/hydra-ai-assistant",
        "Documentation": "https://github.com/openhands/hydra-ai-assistant/blob/main/README.md",
    },
)