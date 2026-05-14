# ARIA - Command Reference Guide

## 🎤 Quick Command Reference

### How to Give Commands

**Voice Mode**:
```
"Hey ARIA" [wait for response] "your command here"
```

**Manual Mode**:
```
Type your command directly and press Enter
```

---

## 📖 Complete Command List

### ⏰ Time & Date Commands

| Command | Response | Example |
|---------|----------|---------|
| what is the time | Speaks current time | "The current time is 14:30:45" |
| what is the date | Speaks current date and day | "Today is Monday, 10-05-2026" |
| current time | Current time | Same as "what is the time" |
| current date | Current date | Same as "what is the date" |

---

### 🔋 System Information Commands

| Command | Response | Example |
|---------|----------|---------|
| battery | Battery percentage and status | "Battery is at 85 percent and charging" |
| battery percentage | Battery level | "Battery is at 72 percent" |
| check battery | Check battery info | Same as "battery" |
| cpu usage | CPU percentage | "CPU usage is at 23 percent" |
| ram usage | RAM usage details | "RAM usage is at 45 percent. Used 7.2 gigabytes out of 16 gigabytes" |
| system report | Full system report | Displays all metrics at once |

---

### 🚀 Application Launch Commands

| Command | Action | Notes |
|---------|--------|-------|
| open notepad | Launches Notepad | Text editor |
| open calculator | Launches Calculator | Windows calculator |
| open paint | Launches Paint | Drawing application |
| open chrome | Launches Google Chrome | Web browser |
| open firefox | Launches Firefox | Web browser |
| open edge | Launches Microsoft Edge | Web browser |
| open file explorer | Launches File Explorer | File manager |
| open task manager | Launches Task Manager | System monitor |
| open code | Launches VS Code | Code editor |

---

### 🌐 Web Browsing Commands

| Command | Action | Notes |
|---------|--------|-------|
| open youtube / youtube | Opens YouTube.com | Video platform |
| open google / google | Opens Google.com | Search engine |
| open github / github | Opens GitHub.com | Code repository |

---

### 📸 Desktop Actions

| Command | Action | Result |
|---------|--------|--------|
| take screenshot / screenshot | Captures screen | Saves to screenshots/ folder with timestamp |
| screenshot please | Take screenshot | Same as above |
| minimize all / minimize windows | Minimizes all open windows | All windows go to taskbar |
| lock screen / lock | Locks the computer | Requires password to unlock |

---

### 🛑 System Control Commands

| Command | Action | Warning |
|---------|--------|---------|
| shutdown / shutdown system | Shuts down computer | Waits 10 seconds before shutting down |
| shutdown computer | System shutdown | ⚠️ Close your work first! |
| restart / restart system | Restarts computer | Waits 10 seconds before restarting |
| restart computer | Computer restart | ⚠️ Close your work first! |
| sleep / sleep mode | Enters sleep mode | Computer goes to low-power state |
| hibernate | Hibernation mode | Computer enters hibernation |

---

### 🔊 Volume Control Commands

| Command | Action | Notes |
|---------|--------|-------|
| volume up / increase volume | Increases volume | One level at a time |
| volume down / decrease volume | Decreases volume | One level at a time |
| mute | Mutes audio | Toggles mute state |

---

### ℹ️ Information & Help Commands

| Command | Response | Details |
|---------|----------|---------|
| who are you | ARIA introduction | "I am ARIA, your Augmented Response..." |
| what is your name | ARIA introduction | Same as "who are you" |
| who am i | User introduction | "You are my user..." |
| help / what can you do | Help information | Lists major command categories |

---

## 🎯 Command Examples by Use Case

### Getting Information
```
"Hey ARIA, what is the time"
"Hey ARIA, battery percentage"
"Hey ARIA, system report"
```

### Launching Applications
```
"Hey ARIA, open chrome"
"Hey ARIA, open notepad"
"Hey ARIA, open file explorer"
```

### Taking Screenshots
```
"Hey ARIA, take screenshot"
"Hey ARIA, screenshot please"
```

### Web Browsing
```
"Hey ARIA, open youtube"
"Hey ARIA, open google"
"Hey ARIA, open github"
```

### System Control
```
"Hey ARIA, lock screen"
"Hey ARIA, minimize all"
"Hey ARIA, shutdown"
```

---

## ⚙️ Advanced Usage

### Custom Commands

Add your own commands in `commands.py`:

```python
# Add to _register_commands()
self.commands['my command'] = self.cmd_my_function

# Add handler
def cmd_my_function(self) -> None:
    """Description of what this command does."""
    self.voice_engine.speak("Response text")
    # Your code here
```

### Voice Settings

Modify `main.py`:
```python
self.voice_engine = VoiceEngine(
    rate=150,     # Slower (100) to Faster (200)
    volume=0.9    # Lower (0.5) to Higher (1.0)
)
```

### Application Paths

Add custom applications in `automation.py`:
```python
app_map = {
    'my app': 'C:\\Program Files\\MyApp\\app.exe',
}
```

---

## 🐛 Troubleshooting Commands

### If ARIA doesn't recognize you:
1. Speak clearly
2. Reduce background noise
3. Ensure microphone is working
4. Try manual mode: `python main.py --manual`

### If commands don't execute:
1. Check spelling
2. Speak complete command
3. Wait for "I'm listening for your command"
4. Try similar command format

### If you hear "I don't recognize that command":
1. Try saying "help" for command list
2. Use manual mode to test command
3. Check logs in `logs/` folder

---

## 📋 Command Categories Summary

**Total Commands**: 50+

- **Time/Date**: 4 commands
- **System Info**: 6 commands
- **Applications**: 9 commands
- **Web Browsing**: 3 commands
- **Desktop**: 3 commands
- **System Control**: 5 commands
- **Volume**: 3 commands
- **Information**: 4 commands

---

## 🎓 Tips for Best Results

1. **Speak Naturally**: Use complete sentences or short phrases
2. **Clear Voice**: Pronounce words distinctly
3. **Good Microphone**: Quality microphone improves accuracy
4. **Quiet Environment**: Reduce background noise
5. **Facing Microphone**: Angle toward the microphone

---

## 🚀 Quick Access Shortcuts

### Most Used Commands
```
"Hey ARIA, what is the time"        # Current time
"Hey ARIA, take screenshot"         # Quick screenshot
"Hey ARIA, battery"                 # Battery check
"Hey ARIA, open chrome"             # Launch browser
"Hey ARIA, help"                    # Get help
```

### System Control
```
"Hey ARIA, lock screen"             # Lock and leave
"Hey ARIA, minimize all"            # Clean desktop
"Hey ARIA, shutdown"                # Shutdown system
"Hey ARIA, restart"                 # Restart system
```

---

## 📞 Need Help?

1. **In-app Help**: Say "help"
2. **Manual Mode**: `python main.py --manual`
3. **Logs**: Check `logs/` folder
4. **README**: Read README.md for full documentation
5. **Quick Start**: See QUICK_START.md

---

**Last Updated**: May 2026
**ARIA Version**: 1.0.0
