
# Suppose your manager asks you to prepare a daily call performance report for the Kotak Treasury application. Instead of manually calculating the success and failure percentages in Excel, you need to automate the calculation using Python.


total_calls = float(input("Enter the total_calls: "))
successfull_calls = float(input("Enter the successfull_calls : "))



print('+'*50)
print(f"Automated call performance report")
print('+'*50)
print(f"Total Calls       : {total_calls}")
print(f"Successfull Calls : {successfull_calls}") 
print(f"Failed Calls      : {total_calls - successfull_calls}")

print(f"Successfull Rate : {((successfull_calls / total_calls) * 100)}%")
print(f"Failure Rate : {((total_calls - successfull_calls)/total_calls)*100} %")

print('+'*50)