import psutil

def get_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('C:\\').percent

    metrics = {
        "cpu_percent": cpu,
        "memory_percent": memory,
        "disk_percent": disk
    }

    values = [cpu, memory, disk]

    if max(values) > 85:
        status = "CRITICAL"
    elif max(values) > 70:
        status = "WARNING"
    else:
        status = "HEALTHY"

    return metrics, status