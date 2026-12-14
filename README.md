# Python DevOps Monitoring Projects

Hands-on Python projects focused on server monitoring, system automation, configuration validation, and logging.

## Projects

### 1. JSON Server Monitoring

Monitors server CPU utilization using Python and JSON configuration.

**Features:**
- Reads server details from JSON
- Checks CPU utilization
- Identifies CRITICAL, WARNING, and NORMAL status

### 2. YAML Server Monitoring

Monitors server CPU, Memory, and Disk usage using YAML configuration.

**Features:**
- YAML configuration parsing
- CPU, Memory, and Disk monitoring
- Input validation
- Dictionary and List validation
- Numeric and resource range validation
- Exception handling
- Logging integration
- Automatic monitoring

### 3. Live System Monitoring

Monitors actual local system resources using Python and psutil.

**Features:**
- Live CPU monitoring
- Live RAM monitoring
- Live Disk monitoring
- Resource threshold checking
- INFO, WARNING, and CRITICAL logging
- Automatic monitoring every 30 seconds
- Graceful shutdown using KeyboardInterrupt

## Resource Thresholds

| Resource Usage | Status |
|---|---|
| Above 80% | CRITICAL |
| Above 65% and up to 80% | WARNING |
| 65% or below | OK |

## Technologies Used

- Python 3
- JSON
- YAML
- psutil
- Python Logging
- Exception Handling
- Git
- GitHub
- VS Code

## Project Structure

```text
python-practices/
│
├── test.py
├── server.json
├── yaml.practice.py
├── servers.yaml
├── live_system_monitor.py
├── README.md
└── .gitignore
```

## Installation

Install the required Python packages:

```bash
python3 -m pip install psutil PyYAML
```

## How to Run

### JSON Server Monitoring

```bash
python3 test.py
```

### YAML Server Monitoring

```bash
python3 yaml.practice.py
```

### Live System Monitoring

```bash
python3 live_system_monitor.py
```

Press `Control + C` to stop live monitoring safely.

## Logging

Monitoring results are stored in local `.log` files.

Log levels:
- INFO
- WARNING
- CRITICAL

Log files are excluded from Git tracking using `.gitignore`.

## Learning Outcomes

- Python fundamentals and operators
- Functions and conditional statements
- Loops and automation
- JSON and YAML file handling
- Input validation
- Exception handling
- System resource monitoring
- Logging and troubleshooting
- Git and GitHub version control

## Author

Python and DevOps Learning Project
