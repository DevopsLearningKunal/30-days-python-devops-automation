# total_servers = int(input("Enter total Number of servers : "))

# healthy_count = 0
# warning_count =0
# critical_count = 0

# for server in range(1,total_servers):
#     print(f"Production_server_{server}")
#     server_name = input("Enter the server Name : ")
#     cpu_utilization = float(input("Enter the Cpu Utilizatoin : "))
#     memmory_utilizatoin = float(input("Enter the Memmory Utlizatoin : "))
#     disk_ulization = float(input("Enter the disk_utilizatoin : "))
#     application = input("Enter applicaton status (Running/stoped)").strip().lower()

#     # print(f"{server_name}  {cpu_utilization} {memmory_utilizatoin} {disk_ulization}  {application_status}")


#     # Step 1: Check CPU status
#     if memmory_utilizatoin >= 90:
#         memmory_status = "CRITICAL"
#         memmory_action = "Immediacte memmory check required ."
#     elif memmory_utilizatoin >= 75:
#         memmory_status = "WARNING"
#         memmory_action = "Investigation Required ."
#     else:
#         memmory_status = "HEALTHY"
#         memmory_action = "No need to check memmory status"
#     # Step 2: Check memory status

#     if cpu_utilization >= 90:
#         cpu_status = "CRITICAL"
#         cpu_action = "Immediacte cpu check required ."
#     elif cpu_utilization >= 75:
#         cpu_status = "WARNING"
#         cpu_action = "Investigation Required ."
#     else:
#         cpu_status = "HEALTHY"
#         cpu_action = "No need to check cpu status"
#     # Step 3: Check disk status

#     if disk_ulization >= 90:
#         disk_status = "CRITICAL"
#         disk_action = "Immediacte  check required ."
#     elif disk_ulization >= 75:
#         disk_status = "WARNING"
#         disk_action = "Investigation Required ."
#     else:
#         disk_status = "HEALTHY"
#         disk_action = "No need to take disk action "

#     # Step 4: Check application status

#     if application == "Running":
#         application_status = "Application is wokring Fine"
#     else:
#         application_status = "Application is not wokring as excepted"
#     # Step 5: Determine overall server status

#     print("=" *70)
#     print("          Overall Server Status            ")
#     print("=" *70)

#     print(f"SERVER NAME             :  {server_name}")
#     print(f"CPU UTILIZATION         : {cpu_utilization} %")
#     print(f"MEMMORY UTILIZATION     : {memmory_utilizatoin} %")
#     print(f"DISK UTILIZATION        : {disk_ulization} %")
#     print(f"APPLICATOIN STATUS      : {application_status}\n")

#     print(f"MEMMORY STATUS          : {memmory_status}")
#     print(f"MEMMORY ACTION          : {memmory_action}\n")

#     print(f"CPU STATUS              :{cpu_status}")
#     print(f"CPU ACTION              :{cpu_action}\n")


#     print(f"DISK STATUS             :{disk_status}")
#     print(f"DISK ACTION             :{disk_action}\n")


#     print("="* 60)
#     print(f"Total servers count  : {total_servers}")

    



#  undestnad the the core login in this code 


# Day 03 - Infrastructure Monitoring Project

total_servers = int(input("Enter total number of servers: "))

healthy_count = 0
warning_count = 0
critical_count = 0

print("=" * 70)
print("INFRASTRUCTURE MONITORING REPORT")
print("=" * 70)

for server in range(1, total_servers + 1):

    print(f"\nProduction Server: {server}")

    server_name = input("Enter server name: ")
    cpu_utilization = float(input("Enter CPU utilization: "))
    memory_utilization = float(input("Enter memory utilization: "))
    disk_utilization = float(input("Enter disk utilization: "))

    application = input(
        "Application status (running/stopped): "
    ).strip().lower()

    # Step 1: CPU monitoring

    if cpu_utilization >= 90:
        cpu_status = "CRITICAL"
    elif cpu_utilization >= 75:
        cpu_status = "WARNING"
    else:
        cpu_status = "HEALTHY"

    # Step 2: Memory monitoring

    if memory_utilization >= 90:
        memory_status = "CRITICAL"
    elif memory_utilization >= 80:
        memory_status = "WARNING"
    else:
        memory_status = "HEALTHY"

    # Step 3: Disk monitoring

    if disk_utilization >= 90:
        disk_status = "CRITICAL"
    elif disk_utilization >= 80:
        disk_status = "WARNING"
    else:
        disk_status = "HEALTHY"

    # Step 4: Application monitoring

    if application == "running":
        application_status = "RUNNING"
    else:
        application_status = "STOPPED"

    # Step 5: Overall server health and counters

    if (
        cpu_status == "CRITICAL"
        or memory_status == "CRITICAL"
        or disk_status == "CRITICAL"
        or application_status == "STOPPED"
    ):
        overall_status = "CRITICAL"
        action = "Investigate and escalate immediately"
        critical_count += 1

    elif (
        cpu_status == "WARNING"
        or memory_status == "WARNING"
        or disk_status == "WARNING"
    ):
        overall_status = "WARNING"
        action = "Monitor affected resources"
        warning_count += 1

    else:
        overall_status = "HEALTHY"
        action = "No action required"
        healthy_count += 1

    # Step 6: Individual server report

    print("=" * 70)
    print("SERVER HEALTH REPORT")
    print("=" * 70)

    print(f"Server Name   : {server_name}")
    print(f"CPU           : {cpu_utilization:.2f}% - {cpu_status}")
    print(f"Memory        : {memory_utilization:.2f}% - {memory_status}")
    print(f"Disk          : {disk_utilization:.2f}% - {disk_status}")
    print(f"Application   : {application_status}")
    print(f"Overall Status: {overall_status}")
    print(f"Action        : {action}")

    print("-" * 70)


# Step 7: Final infrastructure summary

print("=" * 70)
print("INFRASTRUCTURE HEALTH SUMMARY")
print("=" * 70)

print(f"Total Servers    : {total_servers}")
print(f"Healthy Servers  : {healthy_count}")
print(f"Warning Servers  : {warning_count}")
print(f"Critical Servers : {critical_count}")

print("=" * 70)
