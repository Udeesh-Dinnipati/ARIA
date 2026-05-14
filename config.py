"""
ARIA Configuration File
Centralized configuration for ARIA settings
"""

# ============= VOICE ENGINE SETTINGS =============

# Speech rate (words per minute)
# Lower = slower, Higher = faster
SPEECH_RATE = 150

# Voice volume (0.0 - 1.0)
VOICE_VOLUME = 0.9

# Default timeout for voice listening (seconds)
LISTEN_TIMEOUT = 10

# Time limit for listening to one phrase (seconds)
PHRASE_TIME_LIMIT = 15

# ============= COMMAND SETTINGS =============

# Wake word to activate ARIA
WAKE_WORD = "hey aria"

# Minimum confidence for command recognition
COMMAND_CONFIDENCE = 0.5

# ============= AUTOMATION SETTINGS =============

# Directory for saving screenshots
SCREENSHOTS_DIR = "screenshots"

# Directory for logs
LOGS_DIR = "logs"

# Delay before pyautogui actions (seconds)
AUTOMATION_DELAY = 0.1

# ============= APPLICATION MAPPINGS =============

# Application paths for opening applications
APPLICATION_MAP = {
    'notepad': 'notepad.exe',
    'calculator': 'calc.exe',
    'paint': 'mspaint.exe',
    'wordpad': 'wordpad.exe',
    'task manager': 'taskmgr.exe',
    'file explorer': 'explorer.exe',
    'settings': 'ms-settings:',
    'cmd': 'cmd.exe',
    'powershell': 'powershell.exe',
    'control panel': 'control.exe',
    'edge': 'msedge.exe',
    'chrome': 'chrome.exe',
    'firefox': 'firefox.exe',
    'visual studio code': 'code.exe',
    'vscode': 'code.exe',
}

# ============= LOGGING SETTINGS =============

LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR, CRITICAL

LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# ============= SYSTEM MONITORING SETTINGS =============

# Disk path to monitor (Windows)
DISK_PATH = "C:\\"

# ============= FEATURE FLAGS =============

# Enable voice recognition
ENABLE_VOICE = True

# Enable system monitoring
ENABLE_SYSTEM_MONITOR = True

# Enable screenshot functionality
ENABLE_SCREENSHOTS = True

# Enable automation
ENABLE_AUTOMATION = True

# ============= DEBUG SETTINGS =============

DEBUG_MODE = False

VERBOSE_LOGGING = False

# Print all commands to console
PRINT_COMMANDS = True
