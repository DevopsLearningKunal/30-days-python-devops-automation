
total_hours = int(input("Enter the Application Total Hours : "))
down_time   = float(input("Enter the Application Down Time : "))



print("=" * 50)
print("Application Availability & SLA Automation")
print("=" * 50)


total_minitues = total_hours * 60
uptime =total_hours - down_time

availability = (uptime / total_minitues) * 100
down_time = (  down_time / total_minitues) * 100



print(f" total_minitues : {total_minitues} Hours")
print(f" uptime         : {uptime} minutes")
print(f"availability    : {availability} %")
print(f"Downtime_Rate   : {down_time} %")
print("=" * 50)