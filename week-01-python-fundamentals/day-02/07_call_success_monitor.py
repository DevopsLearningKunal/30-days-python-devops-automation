total_calls = int(input("Enter your total Calls : "))
success_calls = int(input("Enter your success Calls : "))


failed_calls = total_calls - success_calls

successRate = (success_calls/total_calls) * 100

FailedRate = (failed_calls/total_calls) *100


if successRate >= 98 :
    status = "HEALTHY"
    action = "No action required"
elif successRate >= 90:
    status = "WARNING"
    action = "Investigate failed calls"
else:
    status = "CRITICAL"
    action = "Escalate to technical team"

print("="*60)
print("          CALL PERFORMANCE MONITORING     ")
print("="*60)

print(f"Tatal Calls   :  {total_calls}")
print(f"Success Calls :  {success_calls}")
print(f"Failed Calls  :  {failed_calls}")
print(f"Success Rate  :  {successRate} %")
print(f"Failed Rate   :  {FailedRate} %")
print(f"Status        :  {status}")
print(f"Action        :  {action}")

print("="*60)

