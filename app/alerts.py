def check_alerts(metrics):
    alerts = []

    if metrics["cpu"] > 80:
        alerts.append("High CPU usage")

    if metrics["memory"] > 80:
        alerts.append("High Memory usage")

    if metrics["disk"] > 90:
        alerts.append("Disk almost full")

    return alerts