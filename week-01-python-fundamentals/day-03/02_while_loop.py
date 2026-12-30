# Undestand the while loop in Python

# The while loop executes repeteadly as long  the condition reamin true.


# attempt = 1

# while attempt <= 5 :
#     print(f"Connection attempt :  {attempt}")
#     attempt +=1 #what is this this is attempt =  attempt + 1

#  Difference between for loop and while loop is 

# For
# --Iterate over a sequence
# --Monitor a list of servers
# --Process multiple log files
# --Process database records

# while
# --Repeat while a condition is True
# --Retry a failed connection
# --Wait for an application to start
# --Monitor until a condition changes

for attempt in range(1,6):
    print(f'Attempt:  {attempt}')

    if attempt == 3:
        print(f"Connection Successful")
        # break;  #here stop the loop 
        continue; # here contine the loop