import yaml
import logging
import time

logging.basicConfig(filename='server_monitor.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
try:
    with open("servers.yaml", "r") as file:
        data = yaml.safe_load(file)

except FileNotFoundError:
    logging.error("servers.yaml file not found.")
    print("Error: servers.yaml file not found.")
    raise SystemExit(1)

except yaml.YAMLError as error:
    logging.error("Invalid YAML format: %s", error)
    print("Error: Invalid YAML format in servers.yaml file.")
    raise SystemExit(1)

if data is None:
    logging.error("servers.yaml file is empty.")
    print("Error: servers.yaml file is empty.")
    raise SystemExit(1)
if not isinstance(data, dict):
    logging.error("Invalid server configuration.")
    print("Error: Expected a dictionary.")
    raise SystemExit(1)
if not isinstance(data.get('server'), list):
    logging.error("Invalid server configuration: server must be a list.")
    print("Error: server configuration must contain a list.")
    raise SystemExit(1)

for server in data['server']:
    if not isinstance(server, dict):
        logging.error("Invalid server configuration: each server must be a dictionary.")
        print("Error: Each server configuration must be a dictionary.")
        raise SystemExit(1)
    if 'name' not in server or 'cpu' not in server or 'memory' not in server or 'disk' not in server:
        logging.error("Invalid server configuration: missing required keys.")
        print("Error: Each server must have 'name', 'cpu', 'memory', and 'disk' keys.")
        raise SystemExit(1)
    if not isinstance(server['cpu'], (int, float)) or not isinstance(server['memory'], (int, float)) or not isinstance(server['disk'], (int, float)):
        logging.error("Invalid server configuration: CPU, Memory, and Disk usage must be numeric.")
        print("Error: CPU, Memory, and Disk usage must be numeric values.")
        raise SystemExit(1)
    if not (0 <= server['cpu'] <= 100) or not (0 <= server['memory'] <= 100) or not (0 <= server['disk'] <= 100):
        logging.error("Invalid server configuration: CPU, Memory, and Disk usage must be between 0 and 100.")
        print("Error: CPU, Memory, and Disk usage must be between 0 and 100.")
        raise SystemExit(1)
    if isinstance(server['cpu'],bool) or isinstance(server['memory'],bool) or isinstance(server['disk'],bool):
        logging.error("Invalid server configuration: CPU, Memory, and Disk usage must be numeric and not boolean.")
        print("Error: CPU, Memory, and Disk usage must be numeric values and not boolean.")
        raise SystemExit(1)

def log_status(server_name, resource_type, usage, status):
    message = f"{server_name} - {resource_type} Usage: {usage}% - Status: {status}"
    if status == "CRITICAL":
        logging.critical(message)
    elif status == "WARNING":
        logging.warning(message)
    else:
        logging.info(message)

def check_resource(usage):
    if usage >= 90:
        return "CRITICAL"
    elif usage >= 75:
        return "WARNING"
    else:
        return "OK"
try:
    while True:
        for server in data['server']:
            print(f"\nServer Name: {server['name']}")
            cpu_status = check_resource(server['cpu'])
            memory_status = check_resource(server['memory'])
            disk_status = check_resource(server['disk'])
            print(f"Disk Status: {server['disk']}% - {disk_status}")
            print(f"CPU Status: {server['cpu']}% - {cpu_status}")
            print(f"Memory Status: {server['memory']}% - {memory_status}")
            log_status(server['name'], "CPU", server['cpu'], cpu_status)
            log_status(server['name'], "Memory", server['memory'], memory_status)
            log_status(server['name'], "Disk", server['disk'], disk_status)
        time.sleep(30)
except KeyboardInterrupt:
    logging.info("Server monitoring stopped.")
    print("\nServer monitoring stopped by user.")
