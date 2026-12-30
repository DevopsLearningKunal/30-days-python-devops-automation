monitoring_hours = int(input("Enter monitoring Hours : "))
downtime_minitues = int(input("Enter DownTime Hours : "))


    
total_miniutes =  monitoring_hours * 60
uptime = total_miniutes - downtime_minitues

avalability = (uptime/total_miniutes) *100



if avalability >= 99.9 :
    status = 'Healthy'
    action = "No Action required"
elif availability >= 99 and availability < 99.9:
    status ='WARNING'
    action = 'Investigate downtime'
else:
    status = 'CRITICAL'
    action = 'Escalate incident'


print('=' * 50)
print("       APPLICATION AVAILABILITY REPORT       ")
print('=' * 50)

print(f'Monitoring Hours        :{monitoring_hours} Hours')
print(f'Total Minitues          :{total_miniutes} Minites')
print(f'DownTime                :{downtime_minitues} Minites')
print(f'Uptime                  :{uptime} Minites')
print(f'Availability            :{avalability} %')
print(f'Status                  :{status}')
print(f'Action                  :{action}')

print('=' * 50)

