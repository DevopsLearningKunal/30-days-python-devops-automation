servers = int(input("Enter the total Number Of servers : "))


print("=" * 60)
print("Server Monitoiring Report")
print("=" * 60)

for server in range(1,servers):
    print(f"Production-Server-{server}")
    print("Health Check Complted \n")

print("=" * 60)

print(f'Total Servers Checked : {servers}')
print("Monitoring Complted.")
print("=" * 60)