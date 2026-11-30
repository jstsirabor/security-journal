## Date: 2026-11-30

### What I tried
```
import json

ip_address = ""
username = ""
events = []

with open("firewall_auth.log", "r") as log:
    for line in log:
        line = line.strip() # remove whitespaces
        if not line:
            continue
        if "Failed" not in line:
            continue

        words = line.split()
        for index, word in enumerate(words):
            if word == "from":
                ip_address = words[index + 1]
            if word == "for":
                username = words[index + 1]
        report_dict = {"Username": username, "ip": ip_address}
        events.append(report_dict)

attacker_data = {}
for report in events:
    ip = report["ip"]
    users = report["Username"]

    if ip not in attacker_data:
        attacker_data[ip] = {"count": 0, "users": []}

    attacker_data[ip]["count"] += 1

    if users not in attacker_data[ip]["users"]:
        attacker_data[ip]["users"].append(users)


blocklist = []
blockdict = {}
for ip, data in attacker_data.items():
    if data["count"] >= 3:
        blockdict = {"ip": ip, "failed_attempts": data["count"], "targeted_users": data[users]}
        blocklist.append(blockdict)

firewall_report = {
    "action": "BLOCK",
    "blocked_ips": blocklist
}

with open("firewall_blocklist.json", "w") as file:
    json.dump(firewall_report, file, indent=4)
    print("file created sucesfully")

--------------------------------------------
{
    "action": "BLOCK",
    "blocked_ips": [
        {
            "ip": "203.0.113.5",
            "failed_attempts": 4,
            "targeted_users": [
                "root",
                "admin"
            ]
        }
    ]
}
```
---

```
import json

swipes = [
    {"emp_id": "101", "door": "Main Entrance"},
    {"emp_id": "102", "door": "Server Room"},
    {"emp_id": "101", "door": "Server Room"},
    {"emp_id": "103", "door": "Main Entrance"},
    {"emp_id": "101", "door": "Main Entrance"}
]

employee_stats = {}

for swipe in swipes:
    emp_id = swipe["emp_id"]
    door = swipe["door"]

    if emp_id not in employee_stats:
        employee_stats[emp_id] = {"total_swipes": 0, "doors_accessed": []}
    employee_stats[emp_id]["total_swipes"] += 1

    if door not in employee_stats[emp_id]["doors_accessed"]:
        employee_stats[emp_id]["doors_accessed"].append(door)

flagged_employees = []

for index, employee in employee_stats.items():
    if employee["total_swipes"] > 2:
        flag_dict = {
            "employee_id": index,
            "swipe_count": employee["total_swipes"],
            "visited_doors": employee["doors_accessed"]
            }
        flagged_employees.append(flag_dict)

audit_report = {
    "status": "AUDIT_COMPLETE",
    "flagged_employees": flagged_employees
}
with open("badge_audit.json", "w") as file:
    json.dump(audit_report, file, indent=4)
    print("Audit report saved")
---------------------------------------------------
{
    "status": "AUDIT_COMPLETE",
    "flagged_employees": [
        {
            "employee_id": "101",
            "swipe_count": 3,
            "visited_doors": [
                "Main Entrance",
                "Server Room"
            ]
        }
    ]
}
```
### What broke
-

### What I learned
- A “ghost variable” is not dead in Python. It remains bound after a loop and can silently contain stale data. That is why it is dangerous.
- `.split()` is useful only when the input format is controlled and validated. Check expected parts before indexing; for `key=value`, prefer `split("=", 1)`.
- Regex will not replace every `.split()` approach. Structured JSON should use `json.load()`, and stable delimiters may be clearer with `split()`. Regex is for genuinely variable text patterns.
- Your “firewall blocker” should remain a simulated blocklist or authorized lab action. Real blocking needs validation, allowlists, audit logs, expiry, and human/organizational approval.
- The CloudTrail exercise taught transferable parsing logic, but real AWS CloudTrail logs are structured JSON and require AWS-specific fields and context.
- These drills resemble small SOC/security-automation tasks, but do not claim they are production-ready tools yet. You are building the right foundations for that work.
```
import json

event_list = []

with open("cloud_trail.log", "r") as log:

    for line in log:
        line = line.strip()
        if not line:
            continue
        line = line.split()

        ip_addr = line[1]
        event = line[2]
        user = line[3].split('=')[1]
        status = line[4].split('=')[1]
        event = {"ip": ip_addr, "event": event, "user": user, "status": status}
        event_list.append(event)

ip_stats = {}
for events in event_list:
    ip = events["ip"]
    event = events["event"]
    user = events["user"]
    status = events["status"]

    if ip not in ip_stats:
        ip_stats[ip] = {"total_attempts": 0, "failed_attempts": 0, "events": []}
    ip_stats[ip]["total_attempts"] += 1

    if status == "Failed":
        ip_stats[ip]["failed_attempts"] += 1

    if event not in ip_stats[ip]["events"]:
        ip_stats[ip]["events"].append(event)

threat_actors = []

for ip, events in ip_stats.items():
    if events["failed_attempts"] >= 2:
        threat_actors_dict = {
            "ip": ip,
            "failed_count": events["failed_attempts"],
            "targeted_events": events["events"]
        }
        threat_actors.append(threat_actors_dict)

cloud_report = {
    "report_type": "CloudTrail Threat Hunt",
    "threat_actors": threat_actors
}

with open("cloud_threat_report.json", "w") as file:
    json.dump(cloud_report, file, indent=4)
    print("file saved successfully")
---------------------------------------
{
    "report_type": "CloudTrail Threat Hunt",
    "threat_actors": [
        {
            "ip": "203.0.113.5",
            "failed_count": 3,
            "targeted_events": [
                "DeleteBucket",
                "CreateUser"
            ]
        }
    ]
}
```

---
```python
import json

details_list = []
with open("api_gateway.log", "r") as log:
    for line in log:
        if not line:
            continue

        line = line.strip()
        line = line.split(" | ")

        ip_address = line[1]
        path = line[3]
        status = line[-1].strip("\n")

        details = {"ip_address": ip_address, "path": path, "status": status}
        details_list.append(details)


ip_stats = {}

for detail in details_list:
    ip_address = detail["ip_address"]
    path = detail["path"]
    status = detail["status"]

    if ip_address not in ip_stats:
        ip_stats[ip_address] = {"total_requests": 0, "failed_requests": 0, "path": []}

    ip_stats[ip_address]["total_requests"] += 1

    if status != "200":
        ip_stats[ip_address]["failed_requests"] += 1

    if path not in ip_stats[ip_address]["path"]:
        ip_stats[ip_address]["path"].append(path)
    
    
alerts = []

for ip, stat in ip_stats.items():
    if stat["failed_requests"] >= 3 or "/admin" in stat["path"]:
        alerts_dict = {
            "ip": ip,
            "failed_attempts": stat["failed_requests"],
            "accessed_paths": stat["path"]
        }
        alerts.append(alerts_dict)

with open("api_threats.json", "w") as file:
    json.dump(alerts, file, indent=4)
    print("File exported successfully")
_____________________________________________________
[
    {
        "ip": "203.0.113.5",
        "failed_attempts": 4,
        "accessed_paths": [
            "/api/login",
            "/admin"
        ]
    }
]
____________________________________________________
get in jorrrrrrrrrr
```
### Commands/code worth remembering
```code

```

### Questions for later
-