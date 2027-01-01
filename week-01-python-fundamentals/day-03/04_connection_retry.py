max_try=5
attempt=1
connection=False



while max_try >= attempt :
    print(f"Connection Attempt : {attempt}")
    connections_status_input  = input("Enter Connection status (Success / Fail): ").strip().lower()


    print(f"Connection status : {attempt}")
    if  connections_status_input ==  "success" :
        connection = True
        print("Connection Status Successful")
        break
    else :
        print("Connection Status Failed .")
        if attempt < max_try:
            print("Retrying connection...")
    attempt  =  attempt +1 


 
print("=" * 60)
print("APPLICATION CONNECTION MONITOR")
print("=" * 60)

if connection:
    print("Application Status : AVAILABLE")
    print(f"Total Attempts     : {attempt}")
    print("Action             : No action required")
else:
    print("Application Status : UNAVAILABLE")
    print(f"Total Attempts     : {max_try}")
    print("Alert              : CRITICAL")
    print("Action             : Investigate and escalate")


print("=" *60)