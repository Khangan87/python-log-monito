def check_memory(memory_usage):
    if memory_usage > 80:
        return "CRITICAL"
    elif memory_usage > 65:
        return "WARNING"
    else:
        return "Normal"