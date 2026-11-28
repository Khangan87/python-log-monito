from monitoring.cpu import check_cpu
from monitoring.memory import check_memory
cpu_usage = 90
memory_usage = 70
cpu_status = check_cpu(cpu_usage)
memory_status = check_memory(memory_usage)
print("CPU Usage:", cpu_usage, "%")
print("CPU Status:", cpu_status)
print("Memory Usage:", memory_usage, "%")
print("Memory Status:", memory_status)