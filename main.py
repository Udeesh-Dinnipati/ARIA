"""
ARIA - Augmented Response & Intelligent Assistant
A JARVIS-style AI Virtual Assistant for Windows
Main entry point
"""

import logging
import sys
import os
from datetime import datetime
import time

# Import custom modules
from voice_engine import VoiceEngine, VOICE_INPUT_AVAILABLE
from automation import DesktopAutomation
from system_monitor import SystemMonitor
from commands import CommandProcessor


# ============= LOGGING CONFIGURATION =============

def setup_logging() -> logging.Logger:
    """
    Configure logging for ARIA.
    
    Returns:
        Logger instance
    """
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    
    log_filename = os.path.join(
        log_dir,
        f"aria_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    )
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger('ARIA')
    logger.info("=" * 60)
    logger.info("ARIA SYSTEM INITIALIZED")
    logger.info("=" * 60)
    
    return logger


# ============= DISPLAY AND FORMATTING =============

def print_banner() -> None:
    """Display ARIA startup banner."""
    banner = """
    
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║    █████╗ ██████╗ ██╗ █████╗                              ║
    ║   ██╔══██╗██╔══██╗██║██╔══██╗                             ║
    ║   ███████║██████╔╝██║███████║                             ║
    ║   ██╔══██║██╔══██╗██║██╔══██║                             ║
    ║   ██║  ██║██║  ██║██║██║  ██║                             ║
    ║   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝  ╚═╝                             ║
    ║                                                           ║
    ║        Augmented Response & Intelligent Assistant         ║
    ║                                                           ║
    ║              Your Personal AI Assistant                   ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    
    """
    print(banner)


def print_startup_message() -> None:
    """Display startup information."""
    message = """
    ┌─────────────────────────────────────────────────────────┐
    │  Welcome to ARIA - Your Personal AI Assistant           │
    │                                                         │
    │  Features:                                              │
    │  ✓ Voice Recognition & Response                         │
    │  ✓ Desktop Automation                                   │
    │  ✓ System Monitoring                                    │
    │  ✓ Application Management                               │
    │  ✓ Web Browsing Control                                 │
    │                                                         │
    │  Wake Word: "Hey ARIA"                                  │
    │  Say the wake word once, then ask for more commands      │
    │                                                         │
    │  Say 'switch off' to close ARIA, or 'shutdown' for the   │
    │  laptop.                                                │
    └─────────────────────────────────────────────────────────┘
    """
    print(message)


# ============= MAIN ARIA CLASS =============

class ARIA:
    """
    Main ARIA Assistant class.
    Orchestrates all components and manages the main event loop.
    """

    def __init__(self):
        """Initialize ARIA assistant."""
        self.logger = logging.getLogger('ARIA')
        self.voice_engine = VoiceEngine(rate=150, volume=0.9)
        self.automation = DesktopAutomation(screenshots_dir="screenshots")
        self.monitor = SystemMonitor()
        self.command_processor = CommandProcessor(
            self.voice_engine,
            self.automation,
            self.monitor,
            shutdown_callback=self.shutdown,
        )
        self.running = True
        self.logger.info("ARIA instance created successfully")

    def get_time_of_day_greeting(self) -> str:
        """Return a greeting string based on the current hour."""
        hour = datetime.now().hour
        if 5 <= hour < 12:
            return "Good morning"
        if 12 <= hour < 18:
            return "Good afternoon"
        if 18 <= hour < 22:
            return "Good evening"
        return "Good night"

    def startup_sequence(self) -> None:
        """
        Run ARIA startup sequence with greeting and system info.
        """
        self.logger.info("Starting ARIA startup sequence")
        
        greeting = self.get_time_of_day_greeting()
        startup_messages = [
            f"{greeting}. I am ARIA, your personal AI assistant.",
            "How can I help you today?"
        ]
        
        for message in startup_messages:
            self.voice_engine.speak(message, log=False)
            time.sleep(0.5)
        
        # Print system info
        print("\n" + "=" * 60)
        print(f"Current Time: {self.monitor.get_current_datetime()}")
        print(f"CPU Usage: {self.monitor.get_cpu_usage()}%")
        print(f"RAM Usage: {self.monitor.get_ram_usage()}%")
        battery = self.monitor.get_battery_percentage()
        if battery != -1:
            print(f"Battery: {battery}%")
        print("=" * 60 + "\n")

    def listen_for_commands(self) -> None:
        """
        Main listening loop.
        Continuously listens for the wake word, then processes commands.
        """
        self.logger.info("Starting command listening loop")
        
        print("\n[LISTENING FOR WAKE WORD: 'Hey ARIA']\n")
        
        while self.running:
            try:
                if self.voice_engine.listen_for_wake_word(wake_word="hey aria"):
                    self.logger.info("Wake word detected!")
                    print("\n[WAKE WORD DETECTED - COMMAND SESSION STARTED]\n")
                    self.voice_engine.speak(
                        "Yes, I'm listening. You can ask me for commands until you say switch off.",
                        log=False,
                    )

                    missed_attempts = 0
                    while self.running:
                        command = self.voice_engine.listen_for_command()
                        if not command:
                            missed_attempts += 1
                            if missed_attempts >= 2:
                                self.voice_engine.speak(
                                    "I did not hear a command. I will wait for the wake word again.",
                                    log=False,
                                )
                                break
                            self.voice_engine.speak(
                                "I didn't catch that. Please say your command again.",
                                log=False,
                            )
                            continue

                        missed_attempts = 0
                        self.logger.info(f"Command received: {command}")
                        self.command_processor.process_command(command)

                        if not self.running:
                            break

                        self.voice_engine.speak(
                            "What else can I do for you?",
                            log=False,
                        )

                    print("\n[LISTENING FOR WAKE WORD: 'Hey ARIA']\n")

            except KeyboardInterrupt:
                self.logger.info("KeyboardInterrupt received")
                self.shutdown()
                break
            
            except Exception as e:
                self.logger.error(f"Error in listening loop: {e}")
                self.voice_engine.speak("An error occurred. Resuming listening.", log=False)

    def handle_manual_input(self) -> None:
        """
        Handle manual text input (for testing without microphone).
        """
        self.logger.info("Starting manual input mode")
        
        print("\n[MANUAL INPUT MODE - Type commands directly]\n")
        print("Type commands without the wake word.")
        print("Type 'switch off', 'exit', or 'quit' to close ARIA.\n")
        
        while self.running:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    self.shutdown()
                    break
                
                self.logger.info(f"Manual input: {user_input}")
                self.command_processor.process_command(user_input)
                
            except KeyboardInterrupt:
                self.logger.info("KeyboardInterrupt received")
                self.shutdown()
                break
            
            except Exception as e:
                self.logger.error(f"Error in manual input mode: {e}")
                print(f"Error: {e}")

    def shutdown(self) -> None:
        """Shutdown ARIA gracefully."""
        self.logger.info("Shutting down ARIA")
        self.running = False
        
        shutdown_message = "ARIA signing off. Goodbye and have a great day."
        self.voice_engine.speak(shutdown_message, log=False)
        
        print("\n" + "=" * 60)
        print("ARIA SHUTDOWN - Thank you for using ARIA!")
        print("=" * 60 + "\n")
        
        self.logger.info("ARIA shutdown complete")

    def run(self, voice_mode: bool = True) -> None:
        """
        Run ARIA.
        
        Args:
            voice_mode: If True, use voice recognition. If False, use manual input.
        """
        try:
            # Startup sequence
            self.startup_sequence()

            if voice_mode and not VOICE_INPUT_AVAILABLE:
                self.logger.warning(
                    "Voice input unavailable (SpeechRecognition and/or microphone backend); "
                    "switching to manual input mode."
                )
                print(
                    "\n[INFO] Voice input is not available.\n"
                    "  Install: pip install -r requirements.txt\n"
                    "  On Python 3.14 Windows, PyAudio may not install without MSVC; "
                    "this project uses sounddevice + numpy instead.\n"
                    "Starting manual input mode.\n"
                )
                voice_mode = False

            # Main loop
            if voice_mode:
                self.listen_for_commands()
            else:
                self.handle_manual_input()
        
        except Exception as e:
            self.logger.critical(f"Critical error: {e}")
            print(f"CRITICAL ERROR: {e}")
            self.shutdown()
            sys.exit(1)


# ============= ENTRY POINT =============

def main():
    """Main entry point for ARIA."""
    try:
        # Display banner and startup info
        print_banner()
        print_startup_message()
        
        # Setup logging
        setup_logging()
        
        # Check for command line arguments
        voice_mode = True
        
        if len(sys.argv) > 1:
            if sys.argv[1] == '--manual' or sys.argv[1] == '-m':
                voice_mode = False
                print("\n[STARTING IN MANUAL INPUT MODE (no microphone required)]\n")
            elif sys.argv[1] == '--help' or sys.argv[1] == '-h':
                print("""
                ARIA - Augmented Response & Intelligent Automation
                
                Usage:
                    python main.py              # Run ARIA with voice recognition
                    python main.py --manual     # Run ARIA with manual text input
                    python main.py --help       # Show this help message
                """)
                sys.exit(0)
        
        # Create and run ARIA
        aria = ARIA()
        aria.run(voice_mode=voice_mode)
    
    except Exception as e:
        print(f"FATAL ERROR: {e}")
        logging.getLogger('ARIA').critical(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
