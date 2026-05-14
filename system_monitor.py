"""
ARIA System Monitor Module
Monitors system resources and provides system information
"""

import psutil
from datetime import datetime
import logging


class SystemMonitor:
    """
    Monitors and reports on system resources and status.
    """

    def __init__(self):
        """Initialize the System Monitor."""
        self.logger = logging.getLogger('SystemMonitor')

    def get_battery_percentage(self) -> int:
        """
        Get current battery percentage.
        
        Returns:
            Battery percentage (0-100)
        """
        try:
            battery = psutil.sensors_battery()
            if battery is None:
                self.logger.warning("No battery found (might be on AC power)")
                return -1
            return int(battery.percent)
        except Exception as e:
            self.logger.error(f"Error getting battery: {e}")
            return -1

    def get_battery_status(self) -> str:
        """
        Get battery status (charging, discharging, etc.).
        
        Returns:
            Battery status string
        """
        try:
            battery = psutil.sensors_battery()
            if battery is None:
                return "Not available"
            
            if battery.power_plugged:
                return "charging"
            else:
                return "discharging"
        except Exception as e:
            self.logger.error(f"Error getting battery status: {e}")
            return "unknown"

    def get_cpu_usage(self) -> float:
        """
        Get current CPU usage percentage.
        
        Returns:
            CPU usage percentage
        """
        try:
            return psutil.cpu_percent(interval=1)
        except Exception as e:
            self.logger.error(f"Error getting CPU usage: {e}")
            return -1

    def get_ram_usage(self) -> float:
        """
        Get current RAM usage percentage.
        
        Returns:
            RAM usage percentage
        """
        try:
            return psutil.virtual_memory().percent
        except Exception as e:
            self.logger.error(f"Error getting RAM usage: {e}")
            return -1

    def get_ram_details(self) -> dict:
        """
        Get detailed RAM information.
        
        Returns:
            Dictionary with RAM stats
        """
        try:
            memory = psutil.virtual_memory()
            return {
                'total_gb': round(memory.total / (1024 ** 3), 2),
                'used_gb': round(memory.used / (1024 ** 3), 2),
                'available_gb': round(memory.available / (1024 ** 3), 2),
                'percent': memory.percent
            }
        except Exception as e:
            self.logger.error(f"Error getting RAM details: {e}")
            return {}

    def get_current_time(self) -> str:
        """
        Get current time in readable format.
        
        Returns:
            Time string (HH:MM:SS)
        """
        return datetime.now().strftime("%H:%M:%S")

    def get_current_date(self) -> str:
        """
        Get current date in readable format.
        
        Returns:
            Date string (DD-MM-YYYY)
        """
        return datetime.now().strftime("%d-%m-%Y")

    def get_day_of_week(self) -> str:
        """
        Get current day of the week.
        
        Returns:
            Day name
        """
        return datetime.now().strftime("%A")

    def get_current_datetime(self) -> str:
        """
        Get full current date and time.
        
        Returns:
            DateTime string
        """
        return datetime.now().strftime("%A, %d %B %Y at %H:%M:%S")

    def get_disk_usage(self, path: str = "/") -> dict:
        """
        Get disk usage for a given path.
        
        Args:
            path: The path to check (default is root)
        
        Returns:
            Dictionary with disk stats
        """
        try:
            disk = psutil.disk_usage(path)
            return {
                'total_gb': round(disk.total / (1024 ** 3), 2),
                'used_gb': round(disk.used / (1024 ** 3), 2),
                'free_gb': round(disk.free / (1024 ** 3), 2),
                'percent': disk.percent
            }
        except Exception as e:
            self.logger.error(f"Error getting disk usage: {e}")
            return {}

    def get_uptime(self) -> str:
        """
        Get system uptime in human-readable format.
        
        Returns:
            Uptime string
        """
        try:
            uptime_seconds = datetime.now().timestamp() - psutil.boot_time()
            hours = int(uptime_seconds // 3600)
            minutes = int((uptime_seconds % 3600) // 60)
            return f"{hours} hours and {minutes} minutes"
        except Exception as e:
            self.logger.error(f"Error getting uptime: {e}")
            return "unknown"

    def get_cpu_count(self) -> dict:
        """
        Get CPU core count information.
        
        Returns:
            Dictionary with CPU count info
        """
        try:
            return {
                'physical_cores': psutil.cpu_count(logical=False),
                'logical_cores': psutil.cpu_count(logical=True)
            }
        except Exception as e:
            self.logger.error(f"Error getting CPU count: {e}")
            return {}

    def get_system_report(self) -> str:
        """
        Generate a comprehensive system report.
        
        Returns:
            System report string
        """
        try:
            battery = self.get_battery_percentage()
            cpu = self.get_cpu_usage()
            ram = self.get_ram_usage()
            time = self.get_current_datetime()
            
            report = f"""
            ===== ARIA SYSTEM REPORT =====
            Time: {time}
            
            CPU Usage: {cpu}%
            RAM Usage: {ram}%
            Battery: {battery}%
            
            Uptime: {self.get_uptime()}
            ==============================
            """
            return report
        except Exception as e:
            self.logger.error(f"Error generating report: {e}")
            return "Error generating report"
