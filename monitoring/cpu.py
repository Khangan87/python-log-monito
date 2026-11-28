def check_cpu (cpu_usage):
    if cpu_usage > 80:
        return "CRITICAL"
    elif cpu_usage > 65:
        return "WARNING"
    else:
        return "Normal"