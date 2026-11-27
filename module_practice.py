from cpu_utils import check_cpu
cpu_usage = 90
status = check_cpu(cpu_usage)
print("CPU Usage:", cpu_usage, "%")
print("CPU Status:", status)
