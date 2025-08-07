#!/bin/bash

# Hydra AI Assistant Installation Script
# This script installs the Hydra AI Assistant and its dependencies

echo "🐍 Hydra AI Assistant Installation Script"
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "✅ Python $python_version detected"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3."
    exit 1
fi

echo "✅ pip3 detected"

# Create virtual environment (optional but recommended)
read -p "🤔 Do you want to create a virtual environment? (y/n): " create_venv

if [[ $create_venv == "y" || $create_venv == "Y" ]]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv hydra_env
    
    echo "🔄 Activating virtual environment..."
    source hydra_env/bin/activate
    
    echo "✅ Virtual environment created and activated"
    echo "💡 To activate it later, run: source hydra_env/bin/activate"
fi

# Install core dependencies
echo "📥 Installing core dependencies..."
pip3 install asyncio requests psutil fastapi uvicorn pydantic

# Install optional dependencies
echo "🎯 Installing optional dependencies..."

# Voice dependencies
read -p "🎤 Install voice recognition and synthesis? (y/n): " install_voice
if [[ $install_voice == "y" || $install_voice == "Y" ]]; then
    echo "📥 Installing voice dependencies..."
    pip3 install speechrecognition pyttsx3
    
    # Platform-specific audio dependencies
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "🐧 Linux detected - installing additional audio dependencies..."
        sudo apt-get update
        sudo apt-get install -y portaudio19-dev python3-pyaudio
        pip3 install pyaudio
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        echo "🍎 macOS detected - installing additional audio dependencies..."
        brew install portaudio
        pip3 install pyaudio
    fi
fi

# Vision dependencies
read -p "📷 Install computer vision and camera support? (y/n): " install_vision
if [[ $install_vision == "y" || $install_vision == "Y" ]]; then
    echo "📥 Installing vision dependencies..."
    pip3 install opencv-python pillow numpy
fi

# AI dependencies
read -p "🤖 Install AI/ML dependencies (OpenAI, etc.)? (y/n): " install_ai
if [[ $install_ai == "y" || $install_ai == "Y" ]]; then
    echo "📥 Installing AI dependencies..."
    pip3 install openai
fi

# Create directories
echo "📁 Creating directories..."
mkdir -p plugins
mkdir -p logs
mkdir -p data

# Set permissions
echo "🔐 Setting permissions..."
chmod +x hydra_ai_assistant.py
chmod +x hydra_demo.py
chmod +x hydra_mobile_interface.py
chmod +x test_hydra.py

# Run tests
echo "🧪 Running basic tests..."
python3 test_hydra.py

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Installation completed successfully!"
    echo ""
    echo "📋 Quick Start:"
    echo "  • Run assistant: python3 hydra_ai_assistant.py"
    echo "  • Run demo: python3 hydra_demo.py"
    echo "  • Start API server: python3 hydra_mobile_interface.py"
    echo "  • Run tests: python3 test_hydra.py"
    echo ""
    echo "📚 Documentation: README.md"
    echo "⚙️  Configuration: hydra_config.json"
    echo ""
    echo "🚀 Hydra AI Assistant is ready to use!"
else
    echo ""
    echo "⚠️  Installation completed but tests failed."
    echo "Please check the error messages above."
    echo "You may need to install additional system dependencies."
fi