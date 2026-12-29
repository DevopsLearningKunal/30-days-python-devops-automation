cpu_utilization = float(input("Enter CPU utilization: "))

if cpu_utilization >= 90:
    status = "CRITICAL"
    action = "Investigate high CPU usage immediately"

elif cpu_utilization >= 75:
    status = "WARNING"
    action = "Monitor CPU utilization"

else:
    status = "HEALTHY"
    action = "No action required"

print("=" * 50)
print("           CPU MONITORING REPORT")
print("=" * 50)

print(f"CPU Utilization : {cpu_utilization:.2f}%")
print(f"Server Status   : {status}")
print(f"Action          : {action}")

print("=" * 50)