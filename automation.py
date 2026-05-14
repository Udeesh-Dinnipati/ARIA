"""
ARIA Automation Module
Handles desktop automation tasks
"""

import pyautogui
import subprocess
import os
import webbrowser
from datetime import datetime
import logging


class DesktopAutomation:
    """
    Manages desktop automation tasks like opening applications,
    taking screenshots, and controlling system features.
    """

    def __init__(self, screenshots_dir: str = "screenshots"):
        """
        Initialize Desktop Automation.
        
        Args:
            screenshots_dir: Directory to save screenshots
        """
        self.screenshots_dir = screenshots_dir
        self.logger = logging.getLogger('DesktopAutomation')
        
        # Disable pyautogui's safety features for faster execution
        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0.1
        
        # Create screenshots directory if it doesn't exist
        os.makedirs(screenshots_dir, exist_ok=True)

    def open_application(self, app_name: str) -> bool:
        """
        Open an application by name.
        
        Args:
            app_name: Name or path of the application
        
        Returns:
            True if successful, False otherwise
        """
        try:
            app_map = {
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
                'visual studio code': 'code.exe'
            }
            
            # Get application path from map or use as-is
            app_path = app_map.get(app_name.lower(), app_name)
            
            # Launch the application
            subprocess.Popen(app_path, shell=True)
            self.logger.info(f"Opening application: {app_name}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error opening application {app_name}: {e}")
            return False

    def take_screenshot(self, filename: str = None) -> str:
        """
        Take a screenshot and save it.
        
        Args:
            filename: Custom filename (without .png extension)
        
        Returns:
            Path to the saved screenshot
        """
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}"
            
            filepath = os.path.join(self.screenshots_dir, f"{filename}.png")
            
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            
            self.logger.info(f"Screenshot saved: {filepath}")
            return filepath
        
        except Exception as e:
            self.logger.error(f"Error taking screenshot: {e}")
            return ""

    def open_website(self, url: str) -> bool:
        """
        Open a website in the default browser.
        
        Args:
            url: The website URL
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if not url.startswith(('http://', 'https://')):
                url = f'https://{url}'
            
            webbrowser.open(url)
            self.logger.info(f"Opening website: {url}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error opening website {url}: {e}")
            return False

    def search_google(self, query: str) -> bool:
        """
        Search Google for a query.
        
        Args:
            query: Search query
        
        Returns:
            True if successful, False otherwise
        """
        try:
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            self.logger.info(f"Google search: {query}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error searching Google: {e}")
            return False

    def open_youtube(self, query: str = None) -> bool:
        """
        Open YouTube or search YouTube.
        
        Args:
            query: Optional search query
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if query:
                url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            else:
                url = "https://www.youtube.com"
            
            webbrowser.open(url)
            self.logger.info(f"Opening YouTube: {query if query else 'homepage'}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error opening YouTube: {e}")
            return False

    def control_volume(self, action: str) -> bool:
        """
        Control system volume (requires nircmd or similar tool).
        
        Args:
            action: 'up', 'down', 'mute', 'unmute'
        
        Returns:
            True if successful
        """
        try:
            # Using keyboard shortcuts instead of system calls
            if action.lower() == 'up':
                pyautogui.press('volumeup')
            elif action.lower() == 'down':
                pyautogui.press('volumedown')
            elif action.lower() == 'mute':
                pyautogui.press('volumemute')
            
            self.logger.info(f"Volume control: {action}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error controlling volume: {e}")
            return False

    def open_file(self, filepath: str) -> bool:
        """
        Open a file with its default application.
        
        Args:
            filepath: Path to the file
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if not os.path.exists(filepath):
                self.logger.error(f"File not found: {filepath}")
                return False
            
            os.startfile(filepath)
            self.logger.info(f"Opening file: {filepath}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error opening file {filepath}: {e}")
            return False

    def open_folder(self, folder_path: str) -> bool:
        """
        Open a folder in File Explorer.
        
        Args:
            folder_path: Path to the folder
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if not os.path.exists(folder_path):
                self.logger.error(f"Folder not found: {folder_path}")
                return False
            
            os.startfile(folder_path)
            self.logger.info(f"Opening folder: {folder_path}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error opening folder {folder_path}: {e}")
            return False

    def type_text(self, text: str, interval: float = 0.05) -> bool:
        """
        Type text using keyboard.
        
        Args:
            text: Text to type
            interval: Delay between keystrokes
        
        Returns:
            True if successful, False otherwise
        """
        try:
            pyautogui.typewrite(text, interval=interval)
            self.logger.info(f"Typed text: {text}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error typing text: {e}")
            return False

    def press_key(self, key: str) -> bool:
        """
        Press a keyboard key.
        
        Args:
            key: Key name (e.g., 'enter', 'tab', 'escape')
        
        Returns:
            True if successful, False otherwise
        """
        try:
            pyautogui.press(key)
            self.logger.info(f"Pressed key: {key}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error pressing key {key}: {e}")
            return False

    def minimize_all_windows(self) -> bool:
        """Minimize all windows (Windows key + M)."""
        try:
            pyautogui.hotkey('win', 'm')
            self.logger.info("Minimized all windows")
            return True
        except Exception as e:
            self.logger.error(f"Error minimizing windows: {e}")
            return False

    def lock_screen(self) -> bool:
        """Lock the screen (Windows key + L)."""
        try:
            pyautogui.hotkey('win', 'l')
            self.logger.info("Locked screen")
            return True
        except Exception as e:
            self.logger.error(f"Error locking screen: {e}")
            return False
