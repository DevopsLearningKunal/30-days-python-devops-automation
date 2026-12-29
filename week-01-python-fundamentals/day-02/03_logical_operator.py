cpu_usage = 70
memmory_usage = 70

if cpu_usage >= 80 or memmory_usage >= 80:
    print(f'Condition is crtilcal Please monitor both cpu : {cpu_usage} and  memmory :{memmory_usage}')
else:
    print(f'No need of contineousaly monitor CPU : {cpu_usage} and memmoryUse : {memmory_usage}')