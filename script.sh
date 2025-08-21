#!/bin/bash

echo "Starting dependency installation script for Gemini-Whisper Chat..."
echo "------------------------------------------------------------------"

# Base dependencies
BASE_DEPS="google-generativeai speechrecognition soundfile transformers accelerate pyaudio"

# Function to install base packages
install_base() {
    echo "Installing base packages: $BASE_DEPS"
    pip install $BASE_DEPS
    if [ $? -ne 0 ]; then
        echo "Error: Failed to install base packages. Please check your pip and Python environment."
        exit 1
    fi
}

# --- OS Detection ---
OS_TYPE="unknown"
if [[ "$(uname)" == "Darwin" ]]; then
    OS_TYPE="macos"
elif [[ "$(uname -s)" == "Linux" ]]; then
    OS_TYPE="linux"
elif [[ "$(uname -s)" =~ MINGW|MSYS|CYGWIN ]]; then
    OS_TYPE="windows"
fi

case $OS_TYPE in
    macos)
        echo "Detected OS: macOS"
        install_base
        echo "------------------------------------------------------------------"
        echo "Installing PyTorch for Apple Silicon (MPS)..."
        pip install torch torchvision torchaudio
        if [ $? -ne 0 ]; then
            echo "Error: Failed to install PyTorch. Please visit https://pytorch.org for manual installation instructions."
            exit 1
        fi
        ;;
    windows)
        echo "Detected OS: Windows (via Git Bash or similar)"
        install_base
        echo "------------------------------------------------------------------"
        echo "For Windows, you must choose the correct PyTorch version."
        echo "Please select the command that matches your hardware:"
        echo ""
        echo "1) If you have an NVIDIA GPU (recommended):"
        echo "   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121"
        echo ""
        echo "2) If you DO NOT have an NVIDIA GPU (CPU only):"
        echo "   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu"
        echo ""
        echo "Please copy and paste the appropriate command into your terminal and run it."
        ;;
    linux)
        echo "Detected OS: Linux"
        install_base
        echo "------------------------------------------------------------------"
        echo "For Linux, you must choose the correct PyTorch version."
        echo "Please select the command that matches your hardware:"
        echo ""
        echo "1) If you have an NVIDIA GPU (recommended):"
        echo "   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121"
        echo ""
        echo "2) If you DO NOT have an NVIDIA GPU (CPU only):"
        echo "   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu"
        echo ""
        echo "Please copy and paste the appropriate command into your terminal and run it."
        ;;
    *)
        echo "Unsupported OS detected. Please install dependencies manually:"
        echo "1. pip install $BASE_DEPS"
        echo "2. Install PyTorch from https://pytorch.org according to your system's specifications."
        exit 1
        ;;
esac

echo "------------------------------------------------------------------"
echo "✅ Installation script has finished."
echo "You can now run the python script with: python gemini_text_chat.py"