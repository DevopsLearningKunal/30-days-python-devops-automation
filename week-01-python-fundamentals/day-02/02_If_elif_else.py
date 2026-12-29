
cpu_usage = 85

if cpu_usage >= 90 :
    print(f"CRITICAL  : {cpu_usage}")
elif cpu_usage >= 80 :
    print(f"Warning : {cpu_usage}")
else:
    print(f"Healthy : {cpu_usage}")

