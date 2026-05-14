"""
ARIA Commands Module
Defines and routes voice commands to appropriate actions
"""

import logging
import os
import subprocess
from typing import Callable, Dict, Optional
from voice_engine import VoiceEngine
from automation import DesktopAutomation
from system_monitor import SystemMonitor


class CommandProcessor:
    """
    Processes and executes voice commands.
    Routes user input to appropriate automation or system functions.
    """

    def __init__(
        self,
        voice_engine: VoiceEngine,
        automation: DesktopAutomation,
        monitor: SystemMonitor,
        shutdown_callback: Optional[Callable[[], None]] = None,
    ):
        """
        Initialize the Command Processor.
        
        Args:
            voice_engine: VoiceEngine instance
            automation: DesktopAutomation instance
            monitor: SystemMonitor instance
            shutdown_callback: Optional function to stop ARIA
        """
        self.voice_engine = voice_engine
        self.automation = automation
        self.monitor = monitor
        self.shutdown_callback = shutdown_callback
        self.logger = logging.getLogger('CommandProcessor')
        
        # Command registry - maps command names to dict with keywords and handler
        self.commands: Dict[str, Dict] = {}
        self._register_commands()

    def _register_commands(self) -> None:
        """Register all available commands."""
        
        # System information commands
        self.commands['time'] = {'keywords': ['time'], 'handler': self.cmd_get_time}
        self.commands['date'] = {'keywords': ['date'], 'handler': self.cmd_get_date}
        self.commands['what is the time'] = {'keywords': ['time'], 'handler': self.cmd_get_time}
        self.commands['what is the date'] = {'keywords': ['date'], 'handler': self.cmd_get_date}
        self.commands['current time'] = {'keywords': ['current', 'time'], 'handler': self.cmd_get_time}
        self.commands['current date'] = {'keywords': ['current', 'date'], 'handler': self.cmd_get_date}
        
        # Battery and system commands
        self.commands['battery'] = {'keywords': ['battery'], 'handler': self.cmd_battery_status}
        self.commands['battery percentage'] = {'keywords': ['battery', 'percentage'], 'handler': self.cmd_battery_status}
        self.commands['check battery'] = {'keywords': ['check', 'battery'], 'handler': self.cmd_battery_status}
        self.commands['cpu usage'] = {'keywords': ['cpu', 'usage'], 'handler': self.cmd_cpu_usage}
        self.commands['ram usage'] = {'keywords': ['ram', 'usage'], 'handler': self.cmd_ram_usage}
        self.commands['system report'] = {'keywords': ['system', 'report'], 'handler': self.cmd_system_report}
        
        # Application launching
        self.commands['open notepad'] = {'keywords': ['open', 'notepad'], 'handler': self.cmd_open_notepad}
        self.commands['open calculator'] = {'keywords': ['open', 'calculator'], 'handler': self.cmd_open_calculator}
        self.commands['open paint'] = {'keywords': ['open', 'paint'], 'handler': self.cmd_open_paint}
        self.commands['open chrome'] = {'keywords': ['open', 'chrome'], 'handler': lambda: self.cmd_open_app('chrome')}
        self.commands['open firefox'] = {'keywords': ['open', 'firefox'], 'handler': lambda: self.cmd_open_app('firefox')}
        self.commands['open edge'] = {'keywords': ['open', 'edge'], 'handler': lambda: self.cmd_open_app('edge')}
        self.commands['open file explorer'] = {'keywords': ['open', 'file', 'explorer'], 'handler': lambda: self.cmd_open_app('file explorer')}
        self.commands['open task manager'] = {'keywords': ['open', 'task', 'manager'], 'handler': lambda: self.cmd_open_app('task manager')}
        self.commands['open code'] = {'keywords': ['open', 'code'], 'handler': lambda: self.cmd_open_app('visual studio code')}
        self.commands['open visual studio code'] = {'keywords': ['open', 'visual', 'studio', 'code'], 'handler': lambda: self.cmd_open_app('visual studio code')}
        self.commands['open vs code'] = {'keywords': ['open', 'vs', 'code'], 'handler': lambda: self.cmd_open_app('visual studio code')}
        
        # Web browsing
        self.commands['open youtube'] = {'keywords': ['open', 'youtube'], 'handler': self.cmd_open_youtube}
        self.commands['youtube'] = {'keywords': ['youtube'], 'handler': self.cmd_open_youtube}
        self.commands['open google'] = {'keywords': ['open', 'google'], 'handler': lambda: self.cmd_open_website('google.com')}
        self.commands['google'] = {'keywords': ['google'], 'handler': lambda: self.cmd_open_website('google.com')}
        self.commands['open github'] = {'keywords': ['open', 'github'], 'handler': lambda: self.cmd_open_website('github.com')}
        self.commands['github'] = {'keywords': ['github'], 'handler': lambda: self.cmd_open_website('github.com')}
        
        # Desktop actions
        self.commands['take screenshot'] = {'keywords': ['take', 'screenshot'], 'handler': self.cmd_take_screenshot}
        self.commands['screenshot'] = {'keywords': ['screenshot'], 'handler': self.cmd_take_screenshot}
        self.commands['screenshot please'] = {'keywords': ['screenshot', 'please'], 'handler': self.cmd_take_screenshot}
        self.commands['minimize all'] = {'keywords': ['minimize', 'all'], 'handler': self.cmd_minimize_windows}
        self.commands['minimize windows'] = {'keywords': ['minimize', 'windows'], 'handler': self.cmd_minimize_windows}
        self.commands['lock screen'] = {'keywords': ['lock', 'screen'], 'handler': self.cmd_lock_screen}
        self.commands['lock'] = {'keywords': ['lock'], 'handler': self.cmd_lock_screen}
        
        # System control
        self.commands['shutdown'] = {'keywords': ['shutdown'], 'handler': self.cmd_shutdown}
        self.commands['shut down'] = {'keywords': ['shut', 'down'], 'handler': self.cmd_shutdown}
        self.commands['shutdown system'] = {'keywords': ['shutdown', 'system'], 'handler': self.cmd_shutdown}
        self.commands['shutdown computer'] = {'keywords': ['shutdown', 'computer'], 'handler': self.cmd_shutdown}
        self.commands['shut down system'] = {'keywords': ['shut', 'down', 'system'], 'handler': self.cmd_shutdown}
        self.commands['shut down computer'] = {'keywords': ['shut', 'down', 'computer'], 'handler': self.cmd_shutdown}
        self.commands['turn off computer'] = {'keywords': ['turn', 'off', 'computer'], 'handler': self.cmd_shutdown}
        self.commands['turn off system'] = {'keywords': ['turn', 'off', 'system'], 'handler': self.cmd_shutdown}
        self.commands['restart'] = {'keywords': ['restart'], 'handler': self.cmd_restart}
        self.commands['restart system'] = {'keywords': ['restart', 'system'], 'handler': self.cmd_restart}
        self.commands['restart computer'] = {'keywords': ['restart', 'computer'], 'handler': self.cmd_restart}
        self.commands['sleep'] = {'keywords': ['sleep'], 'handler': self.cmd_sleep}
        self.commands['sleep mode'] = {'keywords': ['sleep', 'mode'], 'handler': self.cmd_sleep}
        self.commands['hibernate'] = {'keywords': ['hibernate'], 'handler': self.cmd_sleep}
        self.commands['switch off'] = {'keywords': ['switch', 'off'], 'handler': self.cmd_switch_off}
        self.commands['switch off aria'] = {'keywords': ['switch', 'off', 'aria'], 'handler': self.cmd_switch_off}
        self.commands['turn off aria'] = {'keywords': ['turn', 'off', 'aria'], 'handler': self.cmd_switch_off}
        self.commands['exit aria'] = {'keywords': ['exit', 'aria'], 'handler': self.cmd_switch_off}
        self.commands['exit'] = {'keywords': ['exit'], 'handler': self.cmd_switch_off}
        self.commands['quit'] = {'keywords': ['quit'], 'handler': self.cmd_switch_off}

        # Conversational responses
        self.commands['how are you'] = {'keywords': ['how', 'are', 'you'], 'handler': self.cmd_how_are_you}
        self.commands['how are you doing'] = {'keywords': ['how', 'are', 'you', 'doing'], 'handler': self.cmd_how_are_you}
        self.commands['what is your status'] = {'keywords': ['what', 'is', 'your', 'status'], 'handler': self.cmd_how_are_you}
        self.commands['how are you feeling'] = {'keywords': ['how', 'are', 'you', 'feeling'], 'handler': self.cmd_how_are_you}

        # ARIA information
        self.commands['who are you'] = {'keywords': ['who', 'are', 'you'], 'handler': self.cmd_who_are_you}
        self.commands['what is your name'] = {'keywords': ['what', 'is', 'your', 'name'], 'handler': self.cmd_who_are_you}
        self.commands['who am i'] = {'keywords': ['who', 'am', 'i'], 'handler': self.cmd_who_am_i}
        self.commands['help'] = {'keywords': ['help'], 'handler': self.cmd_help}
        self.commands['what can you do'] = {'keywords': ['what', 'can', 'you', 'do'], 'handler': self.cmd_help}
        
        # Volume control
        self.commands['volume up'] = {'keywords': ['volume', 'up'], 'handler': lambda: self.cmd_volume_control('up')}
        self.commands['increase volume'] = {'keywords': ['increase', 'volume'], 'handler': lambda: self.cmd_volume_control('up')}
        self.commands['volume down'] = {'keywords': ['volume', 'down'], 'handler': lambda: self.cmd_volume_control('down')}
        self.commands['decrease volume'] = {'keywords': ['decrease', 'volume'], 'handler': lambda: self.cmd_volume_control('down')}
        self.commands['mute'] = {'keywords': ['mute'], 'handler': lambda: self.cmd_volume_control('mute')}

    def process_command(self, text: str) -> bool:
        """
        Process a user command.
        
        Args:
            text: The recognized text from voice input
        
        Returns:
            True if command was found and executed
        """
        if text is None:
            return False
        
        text = text.lower().strip()
        self.logger.info(f"Processing command: {text}")
        
        # Check for keyword matches
        for command_key, cmd_data in self.commands.items():
            keywords = cmd_data['keywords']
            if all(kw in text for kw in keywords):
                cmd_data['handler']()
                return True
        
        # Command not found
        self.logger.warning(f"Unknown command: {text}")
        self.voice_engine.speak("I don't recognize that command. Try asking for help.")
        return False

    # ============= SYSTEM INFORMATION COMMANDS =============

    def cmd_get_time(self) -> None:
        """Get and speak the current time."""
        time = self.monitor.get_current_time()
        response = f"The current time is {time}."
        self.voice_engine.speak(response)
        self.logger.info(response)

    def cmd_get_date(self) -> None:
        """Get and speak the current date."""
        date = self.monitor.get_current_date()
        day = self.monitor.get_day_of_week()
        response = f"Today is {day}, {date}."
        self.voice_engine.speak(response)
        self.logger.info(response)

    def cmd_battery_status(self) -> None:
        """Get and speak battery status."""
        battery = self.monitor.get_battery_percentage()
        status = self.monitor.get_battery_status()
        
        if battery == -1:
            response = "Battery information is not available."
        else:
            response = f"Battery is at {battery} percent and {status}."
        
        self.voice_engine.speak(response)
        self.logger.info(response)

    def cmd_cpu_usage(self) -> None:
        """Get and speak CPU usage."""
        cpu = self.monitor.get_cpu_usage()
        response = f"CPU usage is at {cpu} percent."
        self.voice_engine.speak(response)
        self.logger.info(response)

    def cmd_ram_usage(self) -> None:
        """Get and speak RAM usage."""
        ram = self.monitor.get_ram_usage()
        ram_details = self.monitor.get_ram_details()
        response = f"RAM usage is at {ram} percent. Used {ram_details.get('used_gb', 0)} gigabytes out of {ram_details.get('total_gb', 0)} gigabytes."
        self.voice_engine.speak(response)
        self.logger.info(response)

    def cmd_system_report(self) -> None:
        """Get and speak a full system report."""
        report = self.monitor.get_system_report()
        cpu = self.monitor.get_cpu_usage()
        ram = self.monitor.get_ram_usage()
        battery = self.monitor.get_battery_percentage()
        
        response = f"System report: CPU at {cpu} percent, RAM at {ram} percent, and battery at {battery} percent."
        self.voice_engine.speak(response)
        self.logger.info(response)
        print(report)

    # ============= APPLICATION LAUNCHING COMMANDS =============

    def cmd_open_notepad(self) -> None:
        """Open Notepad."""
        if self.automation.open_application('notepad'):
            self.voice_engine.speak("Opening Notepad.")
        else:
            self.voice_engine.speak("Failed to open Notepad.")

    def cmd_open_calculator(self) -> None:
        """Open Calculator."""
        if self.automation.open_application('calculator'):
            self.voice_engine.speak("Opening Calculator.")
        else:
            self.voice_engine.speak("Failed to open Calculator.")

    def cmd_open_paint(self) -> None:
        """Open Paint."""
        if self.automation.open_application('paint'):
            self.voice_engine.speak("Opening Paint.")
        else:
            self.voice_engine.speak("Failed to open Paint.")

    def cmd_open_app(self, app_name: str) -> None:
        """Open a generic application."""
        if self.automation.open_application(app_name):
            self.voice_engine.speak(f"Opening {app_name}.")
        else:
            self.voice_engine.speak(f"Failed to open {app_name}.")

    # ============= WEB BROWSING COMMANDS =============

    def cmd_open_youtube(self) -> None:
        """Open YouTube."""
        if self.automation.open_youtube():
            self.voice_engine.speak("Opening YouTube.")
        else:
            self.voice_engine.speak("Failed to open YouTube.")

    def cmd_open_website(self, website: str) -> None:
        """Open a website."""
        if self.automation.open_website(website):
            self.voice_engine.speak(f"Opening {website}.")
        else:
            self.voice_engine.speak(f"Failed to open {website}.")

    # ============= DESKTOP ACTION COMMANDS =============

    def cmd_take_screenshot(self) -> None:
        """Take a screenshot."""
        filepath = self.automation.take_screenshot()
        if filepath:
            self.voice_engine.speak("Screenshot captured successfully.")
            print(f"Screenshot saved to: {filepath}")
        else:
            self.voice_engine.speak("Failed to take screenshot.")

    def cmd_minimize_windows(self) -> None:
        """Minimize all windows."""
        if self.automation.minimize_all_windows():
            self.voice_engine.speak("Minimizing all windows.")
        else:
            self.voice_engine.speak("Failed to minimize windows.")

    def cmd_lock_screen(self) -> None:
        """Lock the screen."""
        self.voice_engine.speak("Locking the screen. See you soon.")
        if not self.automation.lock_screen():
            self.voice_engine.speak("Failed to lock screen.")

    # ============= SYSTEM CONTROL COMMANDS =============

    def cmd_shutdown(self) -> None:
        """Shutdown the system."""
        self.voice_engine.speak("Shutting down the system. Goodbye.")
        self.logger.info("System shutdown initiated")
        os.system("shutdown /s /t 10")

    def cmd_restart(self) -> None:
        """Restart the system."""
        self.voice_engine.speak("Restarting the system.")
        self.logger.info("System restart initiated")
        os.system("shutdown /r /t 10")

    def cmd_sleep(self) -> None:
        """Put system to sleep."""
        self.voice_engine.speak("Going to sleep mode.")
        self.logger.info("System sleep initiated")
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    # ============= ARIA INFORMATION COMMANDS =============

    def cmd_who_are_you(self) -> None:
        """ARIA introduces itself."""
        response = "I am ARIA, your Augmented Response and Intelligent Automation assistant. I'm here to help you with voice commands, desktop automation, and system information. Think of me as your digital JARVIS."
        self.voice_engine.speak(response)
        self.logger.info("ARIA introduced itself")

    def cmd_how_are_you(self) -> None:
        """Respond to how are you queries."""
        response = "I'm doing great, thank you for asking. I'm ready to help whenever you need me."
        self.voice_engine.speak(response)
        self.logger.info("Responded to how are you")

    def cmd_switch_off(self) -> None:
        """Turn ARIA off without shutting down the computer."""
        if self.shutdown_callback:
            self.voice_engine.speak("Switching myself off now. If you need me again, just start me up.")
            self.logger.info("ARIA switch off requested")
            self.shutdown_callback()
        else:
            self.voice_engine.speak("I am unable to switch off right now.")
            self.logger.warning("Shutdown callback not available")

    def cmd_who_am_i(self) -> None:
        """Respond to who am I query."""
        response = "You are my user, and I'm here to assist you with whatever you need."
        self.voice_engine.speak(response)
        self.logger.info("Responded to who am I")

    def cmd_help(self) -> None:
        """Provide help information."""
        help_text = """
        ARIA can help you with:
        - Time and date information
        - Battery and system monitoring
        - Opening applications like Notepad, Chrome, and more
        - Taking screenshots
        - Searching Google and YouTube
        - System control like shutdown and restart
        - And much more!
        
        Just say a command after the wake word, and I'll do my best to help.
        """
        self.voice_engine.speak("I can help with opening applications, checking system information, taking screenshots, and controlling your computer. Say help me search for more options.")
        self.logger.info("Help requested")
        print(help_text)

    # ============= VOLUME CONTROL COMMANDS =============

    def cmd_volume_control(self, action: str) -> None:
        """Control system volume."""
        if self.automation.control_volume(action):
            response = f"Volume {action}."
            self.voice_engine.speak(response)
        else:
            self.voice_engine.speak("Failed to control volume.")
