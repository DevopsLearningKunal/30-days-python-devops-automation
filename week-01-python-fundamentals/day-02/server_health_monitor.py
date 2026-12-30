# Project: Production Server Health Monitoring
# Author: Kunal Shinde
# Day: 02

# 1. Accept user inputs

server_name = input("Enter server name: ")
cpu_usage = float(input("Enter CPU usage: "))
memory_usage = float(input("Enter memory usage: "))
disk_usage = float(input("Enter disk usage: "))

application_status = input(
    "Enter application status (running/stopped): "
).strip().lower()


# 2. CPU monitoring

if cpu_usage >= 90:
    cpu_status = "CRITICAL"
elif cpu_usage >= 75:
    cpu_status = "WARNING"
else:
    cpu_status = "HEALTHY"


# 3. Memory monitoring

if memory_usage >= 90:
    memory_status = "CRITICAL"
elif memory_usage >= 80:
    memory_status = "WARNING"
else:
    memory_status = "HEALTHY"


# 4. Disk monitoring

if disk_usage >= 90:
    disk_status = "CRITICAL"
elif disk_usage >= 80:
    disk_status = "WARNING"
else:
    disk_status = "HEALTHY"


# 5. Overall server health

if (
    cpu_status == "CRITICAL"
    or memory_status == "CRITICAL"
    or disk_status == "CRITICAL"
    or application_status == "stopped"
):
    overall_status = "CRITICAL"
    action = "Investigate and escalate incident immediately"

elif (
    cpu_status == "WARNING"
    or memory_status == "WARNING"
    or disk_status == "WARNING"
):
    overall_status = "WARNING"
    action = "Monitor affected resources"

else:
    overall_status = "HEALTHY"
    action = "No action required"


# 6. Generate monitoring report

print("=" * 65)
print("          SERVER HEALTH MONITORING REPORT")
print("=" * 65)

print(f"Server Name        : {server_name}")

print(f"\nCPU Utilization    : {cpu_usage:.2f}%")
print(f"CPU Status         : {cpu_status}")

print(f"\nMemory Utilization : {memory_usage:.2f}%")
print(f"Memory Status      : {memory_status}")

print(f"\nDisk Utilization   : {disk_usage:.2f}%")
print(f"Disk Status        : {disk_status}")

print(f"\nApplication Status : {application_status.upper()}")

print("-" * 65)

print(f"Overall Status     : {overall_status}")
print(f"Action             : {action}")

print("=" * 65)