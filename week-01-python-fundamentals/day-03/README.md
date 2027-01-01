
# Day 03 - Python Loops for DevOps Automation

## Objective

Learn Python loops to automate repetitive infrastructure
monitoring tasks and reduce manual operational effort.

Build the ability to monitor multiple servers using loops,
conditional statements and dynamic user inputs.

## Topics Covered

- For loop
- While loop
- range() function
- Break and continue
- Increment operators
- Loop counters
- Conditional statements inside loops
- Multiple server monitoring
- Connection retry mechanism

---

## 1. Why Loops Are Important in DevOps

Loops allow engineers to execute repetitive tasks without
writing the same code multiple times.

### Real-World Use Cases

- Monitoring multiple production servers
- Checking Kubernetes pod status
- Processing application logs
- Generating database reports
- Retrying failed API requests
- Automating infrastructure health checks
- Monitoring application availability
- Executing automated backup tasks

---

## 2. For Loop

A for loop iterates over a sequence of items.

### Syntax

```python
for variable in sequence:
    # Execute code
```

### Example

```python
for server in range(1, 6):
    print(f"Checking prod-server-{server}")
```

### Output

```text
Checking prod-server-1
Checking prod-server-2
Checking prod-server-3
Checking prod-server-4
Checking prod-server-5
```

---

## 3. Range Function

The range() function generates a sequence of integers.

### Syntax

```python
range(start, stop, step)
```

| Expression | Output |
|---|---|
| range(5) | 0, 1, 2, 3, 4 |
| range(1, 6) | 1, 2, 3, 4, 5 |
| range(2, 11, 2) | 2, 4, 6, 8, 10 |
| range(5, 0, -1) | 5, 4, 3, 2, 1 |

### Important Points

- Default start value is 0.
- Default step value is 1.
- Stop value is excluded.
- Step cannot be zero.

---

## 4. While Loop

A while loop executes repeatedly while its condition is True.

### Example

```python
attempt = 1

while attempt <= 5:
    print(f"Connection attempt: {attempt}")
    attempt += 1
```

### Output

```text
Connection attempt: 1
Connection attempt: 2
Connection attempt: 3
Connection attempt: 4
Connection attempt: 5
```

### Production Use Cases

- Retrying failed connections
- Waiting for application startup
- Checking service availability
- Polling API responses

### Important

Always define an exit condition to prevent unintended
infinite loops.

---

## 5. Break Statement

The break statement terminates the entire loop.

```python
for attempt in range(1, 6):
    print(f"Attempt: {attempt}")

    if attempt == 3:
        print("Connection successful")
        break
```

### Output

```text
Attempt: 1
Attempt: 2
Attempt: 3
Connection successful
```

---

## 6. Continue Statement

The continue statement skips the current iteration
and moves to the next iteration.

```python
for server in range(1, 6):
    if server == 3:
        continue

    print(f"Checking server {server}")
```

### Output

```text
Checking server 1
Checking server 2
Checking server 4
Checking server 5
```

---

## 7. For Loop vs While Loop

| For Loop | While Loop |
|---|---|
| Iterates over a sequence | Executes while a condition is True |
| Multiple server checks | Connection retries |
| Processing log records | Waiting for application startup |
| Processing database records | Periodic availability checks |

---

# Practical Tasks

## Task 01 - Multiple Server Monitoring

File: `server_check.py`

### Objective

Simulate health checks for multiple production servers.

### Requirements

- Accept total server count dynamically.
- Use a for loop.
- Generate server names dynamically.
- Display simulated health check results.
- Display total servers checked.

### Expected Output

```text
Enter total servers: 3

Checking prod-server-1
Health check completed

Checking prod-server-2
Health check completed

Checking prod-server-3
Health check completed

Total Servers Checked: 3
Monitoring Completed
```

### Concepts Practiced

- Dynamic input
- For loop
- range()
- F-strings

---

## Task 02 - Multiple Server CPU Monitoring

File: `cpu_monitor.py`

### Objective

Monitor CPU utilization across multiple servers and
generate threshold-based alerts.

### Requirements

- Accept total server count.
- Accept CPU utilization for each server.
- Classify each server using conditional statements.
- Display individual server status.

### Monitoring Thresholds

| CPU Utilization | Status |
|---|---|
| >= 90% | CRITICAL |
| >= 75% and below 90% | WARNING |
| Below 75% | HEALTHY |

### Expected Output

```text
prod-server-1 : 65.00% : HEALTHY
prod-server-2 : 85.00% : WARNING
prod-server-3 : 95.00% : CRITICAL
```

---

## Task 03 - Server Health Summary

File: `health_summary.py`

### Objective

Generate a consolidated server health report using
loops, conditions and counters.

### Requirements

- Monitor multiple servers.
- Count healthy servers.
- Count warning servers.
- Count critical servers.
- Display a consolidated summary.

### Expected Output

```text
========================================
       SERVER HEALTH SUMMARY
========================================
Total Servers    : 10
Healthy Servers  : 6
Warning Servers  : 3
Critical Servers : 1
========================================
```

### Concepts Practiced

- Loop counters
- Increment operators
- Conditional statements inside loops
- Report generation

---

## Task 04 - Application Connection Retry

File: `connection_retry.py`

### Objective

Simulate a failed application connection and implement
a bounded retry mechanism.

### Requirements

- Use a while loop.
- Set maximum retry attempts to 5.
- Accept simulated connection status.
- Stop retrying when the connection succeeds.
- Display failure if all attempts are exhausted.

### Expected Output

```text
Connection attempt: 1
Connection failed

Connection attempt: 2
Connection failed

Connection attempt: 3
Connection successful

Application is available
```

### Concepts Practiced

- While loop
- Break statement
- Retry mechanism
- Exit conditions

---

# Final Mini Project

## Multiple Server Infrastructure Health Monitoring

File: `infrastructure_monitor.py`

### Production Scenario

A DevOps engineer is responsible for monitoring multiple
production application servers.

Develop a Python script that collects simulated resource
metrics and generates a consolidated infrastructure report.

### Requirements

- Accept total server count dynamically.
- Accept server name.
- Accept CPU utilization.
- Accept memory utilization.
- Accept disk utilization.
- Accept application status.
- Determine individual resource status.
- Determine overall server status.
- Count healthy, warning and critical servers.
- Display recommended actions.
- Generate a final infrastructure summary.

### Monitoring Thresholds

| Resource | HEALTHY | WARNING | CRITICAL |
|---|---|---|---|
| CPU | Below 75% | 75% to below 90% | >= 90% |
| Memory | Below 80% | 80% to below 90% | >= 90% |
| Disk | Below 80% | 80% to below 90% | >= 90% |
| Application | Running | N/A | Stopped |

### Overall Health Logic

- Any critical resource or stopped application: CRITICAL
- Any warning resource without critical conditions: WARNING
- All resources healthy and application running: HEALTHY

### Expected Output

```text
==================================================
       INFRASTRUCTURE MONITORING REPORT
==================================================

Server Name : prod-server-01
CPU         : 65.00%
Memory      : 70.00%
Disk        : 50.00%
Application : RUNNING
Status      : HEALTHY
Action      : No action required

--------------------------------------------------

Server Name : prod-server-02
CPU         : 85.00%
Memory      : 75.00%
Disk        : 60.00%
Application : RUNNING
Status      : WARNING
Action      : Monitor affected resources

--------------------------------------------------

Server Name : prod-server-03
CPU         : 95.00%
Memory      : 92.00%
Disk        : 85.00%
Application : STOPPED
Status      : CRITICAL
Action      : Investigate and escalate incident

==================================================
          INFRASTRUCTURE SUMMARY
==================================================
Total Servers    : 3
Healthy Servers  : 1
Warning Servers  : 1
Critical Servers : 1
==================================================
```

---

## Test Cases

| CPU | Memory | Disk | Application | Expected |
|---|---|---|---|---|
| 50 | 60 | 70 | running | HEALTHY |
| 75 | 60 | 70 | running | WARNING |
| 50 | 80 | 70 | running | WARNING |
| 50 | 60 | 80 | running | WARNING |
| 90 | 60 | 70 | running | CRITICAL |
| 50 | 90 | 70 | running | CRITICAL |
| 50 | 60 | 90 | running | CRITICAL |
| 50 | 60 | 70 | stopped | CRITICAL |

Additional tests:

- Monitor one server.
- Monitor multiple servers.
- Verify all healthy servers.
- Verify all critical servers.
- Verify mixed server statuses.
- Verify summary counters.
- Verify successful connection retry.
- Verify exhausted connection retries.

---

## Repository Structure

```text
day-03/
├── README.md
├── server_check.py
├── cpu_monitor.py
├── health_summary.py
├── connection_retry.py
└── infrastructure_monitor.py
```

## How to Run

```bash
python3 server_check.py

python3 cpu_monitor.py

python3 health_summary.py

python3 connection_retry.py

python3 infrastructure_monitor.py
```

---

## Common Errors and Troubleshooting

### 1. Incorrect Range

Problem:

```python
range(1, 5)
```

This generates four iterations instead of five.

Solution:

```python
range(1, 6)
```

### 2. Infinite Loop

Problem:

```python
attempt = 1

while attempt <= 5:
    print(attempt)
```

The counter is never incremented.

Solution:

```python
attempt = 1

while attempt <= 5:
    print(attempt)
    attempt += 1
```

### 3. Incorrect Counter Initialization

Counters must be initialized before the loop.

```python
healthy_count = 0
warning_count = 0
critical_count = 0
```

Increment the appropriate counter inside the loop.

### 4. IndentationError

Python uses indentation to identify code blocks.

Use consistent four-space indentation.

### 5. Incorrect Conditional Logic

Check critical thresholds before warning thresholds.

Use OR when any single critical resource should
trigger a critical alert.

### 6. Incorrect Summary Placement

Print individual server reports inside the loop.

Print the consolidated infrastructure summary
outside the loop.

---

## Best Practices

- Follow snake_case naming conventions.
- Use meaningful variable names.
- Avoid duplicate code.
- Use f-strings for report formatting.
- Use two decimal places for utilization percentages.
- Always define loop exit conditions.
- Test threshold boundaries.
- Verify all conditional branches.
- Use counters for consolidated reports.
- Separate monitoring logic from report generation.

---

## Current Limitations

- Server metrics are entered manually.
- Health checks are simulated.
- Connection retries are simulated.
- No actual remote server connectivity.
- Input validation is not implemented.
- Exception handling is not implemented.
- No automated notifications.
- No persistent logging.

These limitations will be addressed in upcoming lessons.

---

## Future Enhancements

- Automatic metric collection using psutil.
- Remote server monitoring using SSH.
- Kubernetes pod health monitoring.
- Automated email and Slack alerts.
- Structured logging.
- JSON-based monitoring reports.
- Scheduled infrastructure health checks.
- Exception handling and input validation.

---

## Learning Outcomes

After completing Day 03, I should be able to:

- Understand for and while loops.
- Use the range() function correctly.
- Understand break and continue.
- Combine loops and conditional statements.
- Monitor multiple servers.
- Implement a bounded retry mechanism.
- Generate consolidated infrastructure reports.


## Errors Encountered and Lessons Learned

| Error | Root Cause | Resolution |
|---|---|---|
| Missing last server | range excludes stop value | Used total_servers + 1 |
| Incorrect application status | Case-sensitive comparison | Compared lowercase strings |
| Incorrect warning thresholds | Used same threshold for all resources | Applied resource-specific thresholds |
| Missing overall health status | Individual conditions were not combined | Used logical OR conditions |
| Counters remained zero | Counters were not incremented | Used += 1 |
| Repeated summary | Summary was inside the loop | Moved summary outside the loop |

## Key Learnings

- Combining loops and conditional statements.
- Implementing resource-specific monitoring thresholds.
- Calculating overall infrastructure health.
- Managing counters across multiple iterations.
- Generating consolidated infrastructure reports.
- Debugging logical errors and boundary conditions.

## Current Limitations

- Metrics are entered manually.
- No actual server connectivity.
- Input validation is not implemented.
- Runtime testing is pending.



## Author

Kunal Shinde

TechOps Engineer | Aspiring DevOps Engineer

Part of the 30 Days of Python for DevOps Automation
learning journey.
