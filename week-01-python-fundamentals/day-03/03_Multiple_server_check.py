servers = int(input("Enter the total Number Of servers : "))



print("=" * 60)
print("Server Monitoiring Report")
print("=" * 60)

for server in range(1, servers + 1):
    print(f"Production-Server-{server}")
    cpu_utilization = float(input(f"Enter Cpu utlization : {server} "))
    if cpu_utilization >= 90:
        status = "Critical",
        action = "Investigate immediately"
    elif cpu_utilization >= 75:
        status = "Warning"
        action = "Monitor CPU usage"
    else:
        status ="Healthy"
        action ="No action required"
    
    print(f"Cpu_Utilization : {cpu_utilization} %")
    print(f"Status          :{status}")
    print(f"Action          :{action}")
    print("Health Check Complted \n")

print("=" * 60)

print(f'Total Servers Checked : {servers}')
print("Monitoring Complted.")
print("=" * 60)