
# Day 02 - Conditional Statements for DevOps

## Objective

Learn Python decision-making and implement
threshold-based infrastructure monitoring.

## Concepts

- if statement
- if-else statement
- if-elif-else statement
- Comparison operators
- Logical operators
- Boolean expressions
- Python indentation

## Practical Tasks

- [ ] CPU utilization monitoring
- [ ] Disk utilization monitoring
- [ ] Application availability monitoring
- [ ] Call success rate monitoring
- [ ] Combined server health monitoring

## Production Use Cases

- Infrastructure health monitoring
- Threshold-based alerting
- Application availability monitoring
- Incident detection
- Performance monitoring

## How to Run

    python3 cpu_monitor.py

## Current Limitations

Metrics are manually entered for learning purposes.
Actual system metrics and automated notifications
will be integrated in future exercises.

## Mistakes and Lessons Learned


### Task 3 - Application Availability Monitoring

File: availability_monitor.py

#### Objective

Calculate application availability and generate
threshold-based alerts.

#### Concepts Practiced

- Arithmetic operators
- Conditional statements
- Logical operators
- Dynamic user input
- SLA availability calculation

#### Error Encountered

Used the OR operator instead of AND while
checking the availability range.

This caused critical availability values
to be incorrectly classified as WARNING.

#### Resolution

Simplified the elif condition because Python
evaluates conditional statements sequentially.

#### Lessons Learned

- Understand the difference between AND and OR.
- Avoid redundant conditions.
- Test every conditional branch.
- Test boundary values.
- Use consistent variable names and decimal formatting.

#### Current Limitations

- Manual input of monitoring metrics.
- Input validation is not implemented.
.
