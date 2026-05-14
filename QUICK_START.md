# ARIA - Quick Start Guide

## ⚡ Get ARIA Running in 5 Minutes

### Prerequisites
- Windows 7 or later
- Python 3.7+ (download from https://www.python.org/downloads/)
- Microphone (optional - use manual mode without it)

### Installation

#### Option 1: Automatic Setup (Recommended)

```bash
# Double-click setup.bat (Windows only)
# Follow the prompts
# Done!
```

#### Option 2: Manual Setup

```bash
# 1. Open Command Prompt in the A.R.I.A folder
# 2. Run:
pip install -r requirements.txt

# 3. That's it!
```

---

## 🚀 Running ARIA

### Choice 1: Voice Mode (With Microphone)

```bash
python main.py
```

**Then**:
1. Listen for: "Listening for wake word: Hey ARIA"
2. Say: "Hey ARIA"
3. Wait for: "I'm listening for your command"
4. Say any command like: "What is the time"
5. ARIA responds!

### Choice 2: Manual Mode (No Microphone)

```bash
python main.py --manual
```

**Then**:
1. Type commands directly
2. Press Enter
3. ARIA responds!

---

## 💬 Popular Commands

```
Time & Date:
  - "what is the time"
  - "what is the date"

System Info:
  - "battery percentage"
  - "cpu usage"
  - "ram usage"
  - "system report"

Applications:
  - "open notepad"
  - "open chrome"
  - "open youtube"
  - "open calculator"

Desktop:
  - "take screenshot"
  - "minimize all"
  - "lock screen"

System Control:
  - "shutdown"
  - "restart"
  - "sleep"

Information:
  - "who are you"
  - "help"
```

---

## 🔧 Troubleshooting

### "Python not found"
- Download Python: https://www.python.org/downloads/
- ✅ **Important**: Check "Add Python to PATH" during installation
- Restart Command Prompt

### "Microphone not working"
- Check Windows Settings → Sound → Microphone
- Try manual mode: `python main.py --manual`
- Verify microphone in Sound Settings

### "Modules not found"
```bash
pip install -r requirements.txt --upgrade
```

### "Audio not working"
- Check Windows Volume
- Go to Settings → Sound
- Ensure speaker is set as default

---

## 📚 Next Steps

1. **Full README**: See `README.md` for complete feature list
2. **Installation Guide**: See `INSTALLATION_GUIDE.md` for detailed setup
3. **Customize**: Edit `config.py` to adjust settings
4. **Add Commands**: Edit `commands.py` to add custom commands

---

## 🎯 Quick Tips

- **Better accuracy**: Speak clearly and face the microphone
- **Manual mode**: Great for testing without microphone
- **Customize**: Edit `config.py` to change voice speed, volume, etc.
- **View logs**: Check `logs/` folder for debugging
- **Screenshots saved**: Automatically saved to `screenshots/` folder

---

## ✨ Features

- ✅ Voice recognition (no API keys needed)
- ✅ Voice response with text-to-speech
- ✅ Desktop automation
- ✅ System monitoring
- ✅ Application launcher
- ✅ Screenshot capture
- ✅ Web browsing control
- ✅ Fully offline (except speech recognition)
- ✅ Professional logging
- ✅ Error handling

---

## 🆘 Still Having Issues?

1. **Check logs**: `logs/aria_log_*.log` files
2. **Try manual mode**: `python main.py --manual`
3. **Verify Python**: `python --version` (should be 3.7+)
4. **Test imports**: 
   ```bash
   python -c "import speech_recognition; import pyttsx3; import pyautogui; import psutil"
   ```
5. **Reinstall**: 
   ```bash
   pip install -r requirements.txt --force-reinstall
   ```

---

## 🎉 You're Ready!

```bash
# Start ARIA
python main.py
```

**Welcome to the future. I am ARIA.**

---

For more detailed help, see `README.md` or `INSTALLATION_GUIDE.md`
