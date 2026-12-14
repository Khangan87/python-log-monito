import psutil
import logging
import time

def check_resource(usage):
    if usage > 80:
        return "CRITICAL"
    elif usage > 65:
        return "WARNING"
    else:
        return "OK"

def log_resource(resource, usage, status):
    message = f"{resource} Usage: {usage}% - Status: {status}"
    if status == "CRITICAL":
        logging.critical(message)
    elif status == "WARNING":
        logging.warning(message)
    else:
        logging.info(message)

logging.basicConfig(
    filename='live_system_monitor.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

try:
    while True:
        cpu_usage = psutil.cpu_percent(interval=1)
        ram_usage = psutil.virtual_memory().percent
        disk_usage = psutil.disk_usage('/').percent

        cpu_status = check_resource(cpu_usage)
        ram_status = check_resource(ram_usage)
        disk_status = check_resource(disk_usage)

        print(f"CPU Usage: {cpu_usage}% - Status: {cpu_status}")
        print(f"RAM Usage: {ram_usage}% - Status: {ram_status}")
        print(f"Disk Usage: {disk_usage}% - Status: {disk_status}")

        log_resource ("cpu", cpu_usage, cpu_status)
        log_resource ("ram", ram_usage, ram_status)
        log_resource ("disk", disk_usage, disk_status)
        time.sleep(30)
except KeyboardInterrupt:
    logging.info("System monitoring stopped by user.")
    print("\nMonitoring stopped by user.")