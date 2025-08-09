# Prerequisites for Syfer Voice Assistant

## 🖥️ System Requirements

### Operating System
- **Windows 10/11** (Primary support)
- **macOS 10.15+** (Limited support)
- **Linux Ubuntu 18.04+** (Limited support)

### Hardware
- **RAM**: Minimum 4GB, Recommended 8GB+
- **Storage**: 5GB free space (for models and dependencies)
- **Microphone**: Any USB or built-in microphone
- **Speakers/Headphones**: For voice responses
- **Internet**: Required for voice recognition and initial setup

## 🐍 Python Requirements

### Python Version
```bash
# Check your Python version
python --version
# or
python3 --version

# Required: Python 3.8 or higher (tested with 3.12)
```

### Python Installation
If Python is not installed:

**Windows:**
1. Download from [python.org](https://www.python.org/downloads/)
2. ✅ Check "Add Python to PATH" during installation
3. ✅ Check "Install pip"

**macOS:**
```bash
# Using Homebrew (recommended)
brew install python

# Or download from python.org
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

## 🔧 Development Tools

### Visual Studio Build Tools (Windows)
Required for compiling PyAudio and other native dependencies.

**Option 1: Visual Studio 2022 Community (Recommended)**
1. Download from [Visual Studio](https://visualstudio.microsoft.com/downloads/)
2. Install with "Desktop development with C++" workload

**Option 2: Build Tools Only**
1. Download [Build Tools for Visual Studio 2022](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022)
2. Install "C++ build tools" workload

**Option 3: Alternative for PyAudio**
```bash
# Use pipwin (Windows package installer)
pip install pipwin
pipwin install pyaudio
```

### macOS Development Tools
```bash
# Install Xcode Command Line Tools
xcode-select --install

# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install audio dependencies
brew install portaudio
```

### Linux Development Tools
```bash
# Ubuntu/Debian
sudo apt install build-essential python3-dev portaudio19-dev

# CentOS/RHEL/Fedora
sudo yum install gcc python3-devel portaudio-devel
# or
sudo dnf install gcc python3-devel portaudio-devel
```

## 🤖 Ollama Setup

### Install Ollama
**Windows/macOS:**
1. Visit [ollama.ai](https://ollama.ai)
2. Download and install the appropriate version
3. Restart your terminal/command prompt

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Download AI Models
```bash
# Start Ollama service (if not auto-started)
ollama serve

# Download recommended models
# Fast model (2GB) - Quick responses
ollama pull phi3:mini

# Better quality model (4.7GB) - More accurate
ollama pull llama3.1:8b

# Verify installation
ollama list
```

## 🎤 Audio System Setup

### Windows Audio
1. **Check microphone permissions:**
   - Settings → Privacy & Security → Microphone
   - Allow apps to access microphone
   - Allow desktop apps to access microphone

2. **Test microphone:**
   ```bash
   # Test in Python
   python -c "import speech_recognition as sr; print(sr.Microphone.list_microphone_names())"
   ```

### macOS Audio
1. **Grant microphone permissions:**
   - System Preferences → Security & Privacy → Privacy → Microphone
   - Allow Terminal and your code editor

2. **Install audio dependencies:**
   ```bash
   brew install portaudio espeak
   ```

### Linux Audio
```bash
# Install audio system
sudo apt install pulseaudio alsa-utils espeak espeak-data

# Test microphone
arecord -l
```

## 🌐 Network Requirements

### Internet Connection
- **Required for:**
  - Google Speech Recognition API
  - Initial Ollama model downloads
  - YouTube video playback
  - Web searches

### Firewall Settings
- **Port 8000**: For web interface (localhost only)
- **Port 11434**: For Ollama API (localhost only)

## 📦 Package Manager Setup

### pip (Python Package Installer)
```bash
# Upgrade pip to latest version
python -m pip install --upgrade pip

# Verify pip installation
pip --version
```

### pipwin (Windows - Optional but Recommended)
```bash
# For easier Windows package installation
pip install pipwin
```

## 🧪 Verification Script

Create and run this verification script to check all prerequisites:

<augment_code_snippet path="check_prerequisites.py" mode="EDIT">
```python
#!/usr/bin/env python3
"""
Syfer Voice Assistant - Prerequisites Checker
Run this script to verify all requirements are met.
"""

import sys
import subprocess
import importlib
import platform

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"🐍 Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 8:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python 3.8+ required")
        return False

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name
    
    try:
        importlib.import_module(import_name)
        print(f"✅ {package_name} is installed")
        return True
    except ImportError:
        print(f"❌ {package_name} is not installed")
        return False

def check_ollama():
    """Check if Ollama is installed and running"""
    try:
        result = subprocess.run(['ollama', 'list'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ Ollama is installed and accessible")
            models = result.stdout.strip()
            if 'phi3:mini' in models or 'llama3.1:8b' in models:
                print("✅ AI models are downloaded")
            else:
                print("⚠️  No AI models found. Run: ollama pull phi3:mini")
            return True
        else:
            print("❌ Ollama is installed but not running")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ Ollama is not installed or not in PATH")
        return False

def check_microphone():
    """Check microphone availability"""
    try:
        import speech_recognition as sr
        mics = sr.Microphone.list_microphone_names()
        print(f"✅ Found {len(mics)} microphone(s)")
        if mics:
            print(f"   Default: {mics[0]}")
        return len(mics) > 0
    except Exception as e:
        print(f"❌ Microphone check failed: {e}")
        return False

def main():
    print("🔍 Checking Syfer Voice Assistant Prerequisites\n")
    
    checks = []
    
    # System info
    print(f"💻 Operating System: {platform.system()} {platform.release()}")
    print(f"🏗️  Architecture: {platform.machine()}\n")
    
    # Python version
    checks.append(check_python_version())
    print()
    
    # Required packages
    print("📦 Checking Python packages:")
    required_packages = [
        ('fastapi', 'fastapi'),
        ('uvicorn', 'uvicorn'),
        ('websockets', 'websockets'),
        ('speech_recognition', 'speech_recognition'),
        ('pyttsx3', 'pyttsx3'),
        ('pyaudio', 'pyaudio'),
        ('ollama', 'ollama'),
        ('gtts', 'gtts'),
        ('pygame', 'pygame'),
        ('psutil', 'psutil'),
    ]
    
    for package, import_name in required_packages:
        checks.append(check_package(package, import_name))
    print()
    
    # Ollama
    print("🤖 Checking Ollama:")
    checks.append(check_ollama())
    print()
    
    # Microphone
    print("🎤 Checking audio system:")
    checks.append(check_microphone())
    print()
    
    # Summary
    passed = sum(checks)
    total = len(checks)
    
    print("=" * 50)
    print(f"📊 Summary: {passed}/{total} checks passed")
    
    if passed == total:
        print("🎉 All prerequisites met! You can run Syfer.")
    else:
        print("⚠️  Some prerequisites are missing. Please install them.")
        print("\n📋 Quick fix commands:")
        print("pip install -r requirements.txt")
        print("ollama pull phi3:mini")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)