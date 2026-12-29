total_disk = int(input("Enter the the Total Disk :"))
used_disk  = int(input("Enter the used disk:  "))


disk_utilizationPercentage = (used_disk /total_disk)*100




if disk_utilizationPercentage >= 90:
    disk_status = 'CRITICAL'
    action = 'Investigate disk space immediately'
elif disk_utilizationPercentage >= 80:
    disk_status = 'WARNING'
    action = 'Monitor disk space'
else:
    disk_status = 'HEALTHY'
    action= 'No action required'



print('+'*55)
print("Disk Utilization Alert Report")
print('+'*55)

print(f'Total_DISK       : {total_disk} GB')
print(f'Used Disk        : {used_disk} GB')
print(f'Avalaible Disk   : {total_disk - used_disk} GB')
print(f'Used Disk        : {disk_utilizationPercentage} %')
print(f'Disk Status      : {disk_status}')
print(f'Action           : {action}')
print('+'*55)
