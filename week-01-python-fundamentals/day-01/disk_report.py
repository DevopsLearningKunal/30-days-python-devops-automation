# # Task 1 — Disk utilization report (5 minutes)
# # Scenario: Your production server has a 500 GB disk, and 387.65 GB is currently used.

dish_utlization_Space_available = 500 
dish_utlization_Space_used = 387.5


print('+'*50)
print(f"Total Disk : {dish_utlization_Space_available} GB")
print(f"Used Disk : {dish_utlization_Space_used}GB")
print(f"Available Disk Space : {dish_utlization_Space_available-dish_utlization_Space_used}GB")
print(f"Disk_utilization :  {(dish_utlization_Space_used / dish_utlization_Space_available)*100} %")

print('+'*50)