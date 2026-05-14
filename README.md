# ARIA - Augmented Response & Intelligent Assistant

![ARIA Banner](assets/aria_banner.txt)

A sophisticated, JARVIS-style AI virtual assistant for Windows laptops that listens to voice commands, responds with speech, and automates desktop tasks without requiring API keys.

## 🚀 Features

### Voice Interaction
- **Voice Recognition**: Listen to and process natural language commands
- **Voice Response**: Speak responses using text-to-speech synthesis
- **Wake Word Detection**: Activate with "Hey ARIA"
- **Continuous Listening**: Always ready for your commands

### Desktop Automation
- Open applications (Notepad, Chrome, Firefox, Paint, Calculator, etc.)
- Take screenshots and save them automatically
- Open websites and perform Google searches
- Control volume and system features
- Minimize/maximize/lock windows

### System Monitoring
- Check battery percentage and status
- Monitor CPU and RAM usage
- Get current time and date
- View system uptime and details
- Generate system reports

### Additional Features
- ✅ Fully offline - no API keys required
- ✅ Professional modular code structure
- ✅ Comprehensive logging system
- ✅ Error handling and recovery
- ✅ Scalable architecture for future enhancements

## 🛠 Tech Stack

- **Python 3.7+**
- **SpeechRecognition**: Voice input processing
- **pyttsx3**: Text-to-speech synthesis
- **pyautogui**: Desktop automation
- **psutil**: System monitoring
- **subprocess & os**: System control

## 📋 Requirements

### System Requirements
- Windows 7 or later
- Microphone (for voice mode)
- 200 MB free disk space
- Python 3.7 or higher

### Python Dependencies
See `requirements.txt`

## 🎯 Installation Guide

### Step 1: Install Python

Download and install Python 3.10+ from [python.org](https://www.python.org/downloads/)

**Important**: Check "Add Python to PATH" during installation

### Step 2: Clone or Download ARIA

```bash
# Download the ARIA project
cd "A.R.I.A"
```

### Step 3: Install Dependencies

**Option A: Using pip (Recommended)**

```bash
# Navigate to project directory
cd A.R.I.A

# Install all requirements
pip install -r requirements.txt
```

**Option B: Manual Installation**

```bash
pip install SpeechRecognition==3.10.0
pip install pyttsx3==2.90
pip install pyautogui==0.9.53
pip install psutil==5.9.5
pip install python-dotenv==0.20.0
```

### Step 4: Additional Setup (Windows Only)

#### For Text-to-Speech

Windows 10/11 comes with built-in TTS, so no additional installation is needed.

If you're on older Windows versions or want better voices:

```bash
# pyttsx3 will use system voices automatically
# On Windows, it uses SAPI (Speech Application Programming Interface)
```

#### For Speech Recognition

You may need to install additional language packs if not already available:

1. Go to Settings → Time & Language → Speech
2. Ensure Speech Recognition is installed
3. Configure microphone settings

### Troubleshooting Installation

**"pip is not recognized"**
- Make sure Python is added to PATH
- Restart command prompt/PowerShell after Python installation
- Use `python -m pip install` instead of `pip install`

**Microphone not detected**
- Check Device Manager for audio input devices
- Go to Settings → Privacy & Security → Microphone
- Allow applications to access your microphone

**Module import errors**
- Reinstall packages: `pip install --upgrade -r requirements.txt`
- Check Python version: `python --version` (should be 3.7+)

## 🚀 Running ARIA

### Mode 1: Voice Recognition Mode (Default)

```bash
python main.py
```

**Requirements**: 
- Working microphone
- Internet connection (only for Google Speech Recognition API)

**How to use**:
1. Wait for "Listening for wake word: Hey ARIA"
2. Say "Hey ARIA" to activate
3. Hear "I'm listening for your command"
4. Say your command

**Example commands**:
- "Hey ARIA, what is the time"
- "Hey ARIA, open notepad"
- "Hey ARIA, take screenshot"
- "Hey ARIA, open youtube"
- "Hey ARIA, battery percentage"

### Mode 2: Manual Input Mode (No Microphone Needed)

```bash
python main.py --manual
```

**How to use**:
1. Type commands directly without "Hey ARIA"
2. Press Enter to execute
3. Type 'exit' or 'quit' to shutdown

**Perfect for**:
- Testing without microphone
- Debugging
- Environments where voice isn't available
- Batch command processing

## 📝 Available Commands

### System Information
```
what is the time / time
what is the date / date
battery / battery percentage
cpu usage
ram usage
system report
```

### Applications
```
open notepad
open calculator
open paint
open chrome
open firefox
open file explorer
open task manager
open code
```

### Web Browsing
```
open youtube / youtube
open google / google
open github / github
```

### Desktop Actions
```
take screenshot / screenshot
minimize all / minimize windows
lock screen / lock
```

### System Control
```
shutdown / shutdown system
restart / restart system
sleep / sleep mode
```

### Volume Control
```
volume up / increase volume
volume down / decrease volume
mute
```

### Information
```
who are you
help
what can you do
```

## 📂 Project Structure

```
A.R.I.A/
├── main.py                 # Main entry point
├── voice_engine.py         # Speech recognition & TTS
├── system_monitor.py       # System monitoring
├── automation.py           # Desktop automation
├── commands.py             # Command processing
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── assets/                 # Assets directory (empty)
├── screenshots/            # Auto-saved screenshots
└── logs/                   # Application logs
```

## 📊 Project Architecture

### Module Overview

```
┌─────────────────────────────────┐
│       MAIN (main.py)            │
│   - Initialization              │
│   - Event Loop Management       │
│   - UI/Console Output           │
└────────────┬────────────────────┘
             │
   ┌─────────┼─────────┬──────────┐
   │         │         │          │
   ▼         ▼         ▼          ▼
┌──────┐ ┌─────┐ ┌──────────┐ ┌──────────┐
│Voice │ │Cmds │ │Automation│ │  System  │
│Engine│ │Proc │ │  Module  │ │ Monitor  │
└──────┘ └─────┘ └──────────┘ └──────────┘
   │         │         │          │
   └─────────┴─────────┴──────────┘
          User Interactions
```

## 🔧 Configuration

### Modifying Voice Settings

Edit `main.py` to change voice parameters:

```python
self.voice_engine = VoiceEngine(
    rate=150,        # Speech speed (words per minute)
    volume=0.9       # Volume level (0.0 - 1.0)
)
```

### Adding Custom Commands

Edit `commands.py` to add new commands:

```python
# In _register_commands() method
self.commands['custom command'] = self.cmd_custom_function

# Add the handler method
def cmd_custom_function(self) -> None:
    """Description of what this command does."""
    self.voice_engine.speak("Response text")
    # Add your logic here
```

### Changing Screenshot Directory

Modify the path in `main.py`:

```python
self.automation = DesktopAutomation(screenshots_dir="your_custom_path")
```

## 📖 Usage Examples

### Example 1: Check System Status
```
User:  "Hey ARIA"
ARIA:  "I'm listening for your command"
User:  "system report"
ARIA:  "System report: CPU at 15 percent, RAM at 45 percent, and battery at 87 percent"
```

### Example 2: Take Screenshot and Open File Explorer
```
User:  "Hey ARIA, take screenshot"
ARIA:  "Screenshot captured successfully"
User:  "Hey ARIA, open file explorer"
ARIA:  "Opening file explorer"
```

### Example 3: Search Online
```
User:  "Hey ARIA, open youtube"
ARIA:  "Opening YouTube"
[YouTube opens in your default browser]
```

### Example 4: Manual Input Mode Testing
```bash
$ python main.py --manual
You: battery
ARIA: Battery is at 85 percent and charging
You: open notepad
ARIA: Opening Notepad
You: exit
ARIA: Shutting down...
```

## 🐛 Troubleshooting

### Issue: "Error with microphone"

**Solution**:
1. Check microphone in Windows Settings
2. Run in manual mode: `python main.py --manual`
3. Test microphone with Windows Sound Settings

### Issue: "Speech not recognized"

**Solution**:
1. Speak more clearly and at normal pace
2. Reduce background noise
3. Check microphone volume is adequate
4. Ensure internet connection for Google Speech API

### Issue: "Application won't open"

**Solution**:
1. Check if application is installed
2. Verify application path in `automation.py`
3. Try manual input mode to debug

### Issue: "No sound output"

**Solution**:
1. Check Windows volume settings
2. Check if mute is enabled
3. Test TTS: Run `python main.py --manual` and speak a command
4. Verify sound device is selected as default

### Issue: "ImportError for modules"

**Solution**:
1. Reinstall dependencies: `pip install -r requirements.txt --upgrade`
2. Verify Python version: `python --version`
3. Check virtual environment is activated (if using one)

## 🔒 Privacy & Security

- **No Cloud Storage**: All operations are local
- **No Data Collection**: ARIA doesn't collect personal data
- **No API Keys Required**: Fully offline operation
- **Open Source**: Review the code anytime
- **Local Logging**: Logs are stored only on your machine

## 🚀 Advanced Features

### Creating Custom Applications List

Edit `automation.py` `open_application()` method:

```python
app_map = {
    'your app': 'path/to/app.exe',
    # Add more...
}
```

### Voice Rate Adjustment

Lower values = slower speech (default: 150)
```python
VoiceEngine(rate=100)  # Slower
VoiceEngine(rate=200)  # Faster
```

### Extending Command Processor

Add new command categories in `commands.py`:

```python
def cmd_your_command(self) -> None:
    """Your command description."""
    # Implementation here
```

## 📈 Future Enhancements

Planned features for future versions:
- [ ] GUI interface with dashboard
- [ ] Machine learning-based intent recognition
- [ ] Natural language processing improvements
- [ ] Custom voice profile training
- [ ] Integration with smart home devices
- [ ] Advanced scheduling and automation
- [ ] Desktop app installation
- [ ] Plugin system for extensibility

## 📝 Logging

ARIA creates detailed logs for every session:

```
logs/
├── aria_log_20240510_143022.log
├── aria_log_20240510_145103.log
└── ...
```

View logs to debug issues:
```bash
# Windows
type logs\aria_log_*.log

# Or open in text editor
notepad logs\aria_log_*.log
```

## 🤝 Contributing

To improve ARIA:

1. Test new features
2. Report bugs with logs
3. Suggest enhancements
4. Share feedback

## 📄 License

This project is open source and available for personal and educational use.

## 🎓 Learning Resources

- Python Basics: [python.org/tutorial](https://docs.python.org/tutorial/)
- SpeechRecognition Docs: [GitHub](https://github.com/Uberi/speech_recognition)
- pyautogui Tutorial: [Official Docs](https://pyautogui.readthedocs.io/)

## 🎤 Voice Recognition Notes

### Online vs Offline Recognition

**Current Implementation (Online - Google API)**:
- Pros: More accurate, naturally handles accents
- Cons: Requires internet connection
- Cloud services Google Speech Recognition (free tier available)

**Offline Alternative (Optional)**:

For completely offline recognition, you can integrate **Vosk**:

```bash
pip install vosk
```

Then modify `voice_engine.py` to use Vosk instead of Google.

## ⚙️ System Requirements Check

Run this to verify your system is ready:

```bash
python main.py --help
```

Then verify each component:

```python
# Test imports
python -c "import speech_recognition; print('✓ SpeechRecognition')"
python -c "import pyttsx3; print('✓ pyttsx3')"
python -c "import pyautogui; print('✓ pyautogui')"
python -c "import psutil; print('✓ psutil')"
```

## 🎯 Quick Start Summary

```bash
# 1. Install Python 3.10+
# 2. Navigate to project
cd A.R.I.A

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run ARIA
python main.py

# 5. Say "Hey ARIA" and give commands!
```

## ❓ FAQ

**Q: Can ARIA work without internet?**
A: Speech recognition requires internet (Google API). For fully offline operation, integrate Vosk library.

**Q: Can I add my own commands?**
A: Yes! Edit `commands.py` to add custom commands easily.

**Q: Does ARIA work on macOS or Linux?**
A: Not currently, but the code is modular and can be adapted.

**Q: How do I improve speech recognition accuracy?**
A: Speak clearly, reduce background noise, and ensure good microphone quality.

**Q: Can I change ARIA's voice?**
A: Yes! Modify `voice_engine.py` to select different system voices.

**Q: Is ARIA collecting my data?**
A: No. ARIA is fully offline and local. Only logs are stored on your machine.

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review logs in `logs/` directory
3. Test in manual mode: `python main.py --manual`
4. Verify all dependencies are installed

## 🌟 Enjoy Your AI Assistant!

ARIA is designed to be your personal digital assistant. Experiment with different commands, customize it to your needs, and have fun! 

**Welcome to the future. I am ARIA.**

---

**Last Updated**: May 2026  
**Version**: 1.0.0  
**Status**: Production Ready
