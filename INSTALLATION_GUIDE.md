# ARIA - Complete Installation Guide

## 📋 Table of Contents
1. [System Requirements](#system-requirements)
2. [Pre-Installation Checklist](#pre-installation-checklist)
3. [Step-by-Step Installation](#step-by-step-installation)
4. [Verification & Testing](#verification--testing)
5. [Troubleshooting](#troubleshooting)
6. [First Run](#first-run)

---

## System Requirements

### Minimum Requirements
- **OS**: Windows 7, 8, 10, or 11
- **Python**: 3.7 or higher (3.10+ recommended)
- **RAM**: 4 GB minimum
- **Disk Space**: 500 MB
- **Microphone**: Required for voice mode (not for manual mode)
- **Internet**: Required for speech recognition (Google API)

### Recommended Setup
- **OS**: Windows 10 or 11
- **Python**: 3.10 or 3.11
- **RAM**: 8 GB or higher
- **Processor**: Intel i5 or equivalent or higher
- **Microphone**: Quality USB microphone for better recognition

---

## Pre-Installation Checklist

Before installing ARIA, ensure:

- [ ] You have administrator access to your computer
- [ ] Windows is updated (Settings → Update & Security)
- [ ] You have a microphone connected (or planning to use manual mode)
- [ ] Internet connection is active
- [ ] You have at least 500 MB free disk space
- [ ] You're familiar with command line/terminal basics

---

## Step-by-Step Installation

### Phase 1: Python Installation

#### For Windows 10/11

1. **Download Python**
   - Visit https://www.python.org/downloads/
   - Click "Download Python 3.10" (or latest version)
   - Choose the Windows installer

2. **Run Python Installer**
   - Double-click the downloaded `.exe` file
   - **IMPORTANT**: ✅ Check "Add Python to PATH"
   - Select "Install Now" or customize installation
   - Wait for installation to complete

3. **Verify Python Installation**
   - Open Command Prompt (Win + R, type `cmd`, press Enter)
   - Type: `python --version`
   - You should see: `Python 3.10.x` (or your version)

   If you get "python not found":
   - Python was not added to PATH
   - Reinstall Python and ensure "Add Python to PATH" is checked

---

### Phase 2: Project Setup

#### Step 1: Navigate to ARIA Folder

```bash
# Open Command Prompt or PowerShell

# Navigate to your Desktop/ARIA folder
cd Desktop\A.R.I.A

# Verify you're in the right folder
dir

# You should see: main.py, voice_engine.py, requirements.txt, etc.
```

#### Step 2: Create Virtual Environment (Optional but Recommended)

Virtual environments keep your project dependencies isolated:

```bash
# Create virtual environment
python -m venv aria_env

# Activate virtual environment
# On Command Prompt:
aria_env\Scripts\activate

# On PowerShell:
aria_env\Scripts\Activate.ps1

# Note: Your command prompt should now show (aria_env) at the beginning
```

#### Step 3: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# This will install:
# - SpeechRecognition (voice input)
# - pyttsx3 (voice output)
# - pyautogui (desktop automation)
# - psutil (system monitoring)
# - python-dotenv (configuration)

# Wait for installation to complete...
# You should see "Successfully installed" messages
```

---

### Phase 3: Microphone Setup (For Voice Mode)

1. **Check Microphone Connection**
   - Physically connect your microphone or ensure internal mic works
   - Look at system tray for microphone icon

2. **Configure Windows Microphone**
   - Settings → Privacy & Security → Microphone
   - Toggle "Microphone access for this device" to ON
   - Allow apps to access microphone

3. **Test Microphone**
   - Settings → System → Sound
   - Look for microphone input level
   - Speak into microphone
   - Verify input level moves (not flat)

4. **Adjust Microphone Settings**
   - Sound Settings → Advanced
   - Input: Select your microphone
   - Test input level and adjust if needed

---

### Phase 4: Verify Installation

```bash
# Test each module individually

# Test Python
python --version

# Test SpeechRecognition
python -c "import speech_recognition; print('✓ SpeechRecognition OK')"

# Test pyttsx3
python -c "import pyttsx3; print('✓ pyttsx3 OK')"

# Test pyautogui
python -c "import pyautogui; print('✓ pyautogui OK')"

# Test psutil
python -c "import psutil; print('✓ psutil OK')"

# If all show ✓, you're ready!
# If any fail, reinstall that package: pip install package_name
```

---

## Verification & Testing

### Test 1: Import Check

```bash
python -c "from main import ARIA; print('All modules loaded successfully!')"
```

If successful, you should see:
```
All modules loaded successfully!
```

### Test 2: Manual Mode Test (No Microphone Required)

```bash
# Run in manual input mode
python main.py --manual

# You should see ARIA banner and system info

# Try typing: time
# ARIA should respond with the current time

# Try typing: battery
# ARIA should respond with battery percentage

# Type: exit
# ARIA should shutdown gracefully
```

### Test 3: Voice Mode Test (With Microphone)

```bash
# Run in voice mode
python main.py

# Wait for "Listening for wake word: 'Hey ARIA'"

# Speak clearly: "Hey ARIA"
# Wait for "I'm listening for your command"

# Speak a command: "What is the time"
# ARIA should speak the current time

# Press Ctrl+C to exit
```

---

## Troubleshooting

### Problem 1: "Python is not recognized"

**Cause**: Python not added to PATH during installation

**Solution**:
1. Uninstall Python (Control Panel → Programs → Uninstall)
2. Reinstall Python from python.org
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Restart Command Prompt

**Alternative**: Use full path:
```bash
C:\Users\YourName\AppData\Local\Programs\Python\Python310\python.exe --version
```

---

### Problem 2: "pip is not recognized"

**Cause**: pip not configured correctly

**Solution**:
```bash
# Try using python module directly
python -m pip install -r requirements.txt

# Or upgrade pip first
python -m pip install --upgrade pip
```

---

### Problem 3: "ModuleNotFoundError: No module named 'speech_recognition'"

**Cause**: Dependencies not installed

**Solution**:
```bash
# Reinstall all dependencies
pip install -r requirements.txt --upgrade

# Or install manually
pip install SpeechRecognition==3.10.0
pip install pyttsx3==2.90
pip install pyautogui==0.9.53
pip install psutil==5.9.5
```

---

### Problem 4: "Microphone not found" Error

**Cause**: Microphone not configured or not connected

**Solution**:
1. Check physical connection (USB microphone) or drivers (internal mic)
2. Go to Windows Sound Settings (Settings → Sound)
3. Check if microphone appears in Input Devices
4. Right-click microphone → "Set as default device"
5. Test microphone in Sound Settings
6. Try manual mode: `python main.py --manual`

---

### Problem 5: "No audio output" / "ARIA not speaking"

**Cause**: Audio device not working or muted

**Solution**:
1. Check Windows volume in system tray
2. Settings → Sound → Volume
3. Check if speaker is set as default output
4. Test speakers with Windows test sound
5. Unmute ARIA in volume mixer if needed
6. Run in manual mode and test: `python main.py --manual`

---

### Problem 6: "Internet connection required" Error

**Cause**: No internet while using Google Speech API

**Solution**:
1. Check internet connection
2. Verify firewall not blocking Python
3. Try in manual mode (offline): `python main.py --manual`
4. For fully offline, implement Vosk library (advanced)

---

### Problem 7: "Error taking screenshot"

**Cause**: Permission issues or invalid path

**Solution**:
1. Ensure `screenshots` folder exists
2. Check folder permissions (right-click → Properties)
3. Verify you have write permissions
4. Try creating the folder manually:
   ```bash
   mkdir screenshots
   ```

---

### Problem 8: Application Won't Open

**Cause**: Application path incorrect or not installed

**Solution**:
1. Check if application is installed on your PC
2. For custom applications, add path to `automation.py`
3. Try different application names (see command list in README)
4. Example for Chrome:
   ```python
   'chrome': 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
   ```

---

### Problem 9: "Permission Denied" When Installing

**Cause**: Not running as administrator

**Solution**:
1. Open Command Prompt as Administrator
   - Right-click Command Prompt → Run as administrator
2. Then run: `pip install -r requirements.txt`

---

### Problem 10: Module Update Issues

**Cause**: Old versions of modules cached

**Solution**:
```bash
# Clear pip cache
pip cache purge

# Reinstall everything fresh
pip install -r requirements.txt --force-reinstall --no-cache-dir
```

---

## First Run

### What to Expect

1. **Startup Banner**
   - ASCII art ARIA logo displayed
   - System information shown (time, CPU, RAM, battery)

2. **Voice/Manual Mode**
   - Voice mode: "Listening for wake word: Hey ARIA"
   - Manual mode: "Type commands directly"

3. **First Command**
   - Wake word detected or manual input
   - ARIA responds with action or feedback
   - Logs created in `logs/` folder

### Initial Troubleshooting

If ARIA doesn't start:

1. **Check errors**
   ```bash
   # Run with verbose output
   python main.py 2>&1 | more
   ```

2. **Check logs**
   ```bash
   # View latest log
   type logs\aria_log_*.log
   ```

3. **Test manual mode**
   ```bash
   python main.py --manual
   ```

---

## System Optimization

### For Better Performance

1. **Close unnecessary applications** before running ARIA
2. **Update Windows** (Settings → Update & Security)
3. **Update drivers**, especially audio drivers
4. **Reduce background noise** for better voice recognition
5. **Use wired microphone** instead of wireless for stability

### For Better Voice Recognition

1. Speak clearly and naturally
2. Reduce background noise (not in noisy environment)
3. Ensure good microphone quality
4. Face the microphone directly
5. Use proper English pronunciation

---

## Next Steps

After successful installation:

1. **Read README.md** for full feature list
2. **Try different commands** (see Available Commands section)
3. **Customize config.py** for your preferences
4. **Add custom commands** to commands.py
5. **Explore logs** to understand how ARIA works

---

## Getting Help

### Useful Commands for Troubleshooting

```bash
# Show Python info
python --version

# List installed packages
pip list

# Check specific package
pip show speech_recognition

# Test import
python -c "import speech_recognition; print(speech_recognition.__version__)"

# See full error details
python main.py --verbose

# Run in manual mode for testing
python main.py --manual

# Check system resources
python -c "import psutil; print(f'RAM: {psutil.virtual_memory().percent}%')"
```

---

## Uninstallation

To remove ARIA:

```bash
# Remove virtual environment (if created)
rmdir aria_env /s /q

# Or just delete ARIA folder
# Delete entire A.R.I.A folder from Desktop
```

To uninstall Python packages only:
```bash
pip uninstall -r requirements.txt -y
```

---

## System Requirements Check Script

Create a file called `check_system.py`:

```python
import sys
print(f"Python Version: {sys.version}")
print(f"Python Executable: {sys.executable}")

try:
    import speech_recognition
    print("✓ SpeechRecognition installed")
except:
    print("✗ SpeechRecognition NOT installed")

try:
    import pyttsx3
    print("✓ pyttsx3 installed")
except:
    print("✗ pyttsx3 NOT installed")

try:
    import pyautogui
    print("✓ pyautogui installed")
except:
    print("✗ pyautogui NOT installed")

try:
    import psutil
    print("✓ psutil installed")
except:
    print("✗ psutil NOT installed")

print("\nIf all show ✓, you're ready to run ARIA!")
```

Run it:
```bash
python check_system.py
```

---

## Installation Successful! 🎉

You're now ready to use ARIA. Start with:

```bash
python main.py --manual
```

Then try voice mode:
```bash
python main.py
```

**Welcome to ARIA - Your Personal AI Assistant!**

---

**Need more help?**
- Check README.md for command reference
- Review logs in `logs/` folder for error details
- Try manual mode first: `python main.py --manual`
- Verify all dependencies: `python -m pip list`
