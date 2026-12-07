"""
The Scenario:
You are analyzing an API Gateway log. You need to identify attackers and flag any IP that either fails authentication 3+ times OR tries to access the /admin endpoint.

Step 1: Create the log file
Run this in your terminal:

bash
cat > api_gateway.log << 'EOF'
2026-11-25T10:00:00Z | 192.168.1.50 | GET | /api/users | 200
2026-11-25T10:01:00Z | 203.0.113.5 | POST | /api/login | 401
2026-11-25T10:02:00Z | 203.0.113.5 | POST | /api/login | 401
2026-11-25T10:03:00Z | 203.0.113.5 | GET | /admin | 403
2026-11-25T10:04:00Z | 198.51.100.10 | GET | /api/users | 200
2026-11-25T10:05:00Z | 203.0.113.5 | POST | /api/login | 500
EOF
Step 2: The Parsing Loop

Read the file line by line.

Strip newlines.

Split the line by the pipe character: line.split(' | ').
(Note the spaces inside the quotes! " | ")

Extract:

ip (Index 1)

path (Index 3)

status (Index 4).
(Hint: The status has a hidden newline at the end if you don't strip it, but since you already stripped the line, you are fine).

Step 3: The Aggregation
Create a dictionary ip_stats = {}.
For each parsed line, build the structure:

python
ip_stats[ip] = {"total_requests": 0, "failed_requests": 0, "paths": []}
Increment total_requests.

If status is NOT "200", increment failed_requests.

Add the path to the list (no duplicates).

Step 4: The Threat Logic (The Hard Part)
Create an empty list alerts = [].

Loop through ip_stats.items().
For each IP, you must trigger an alert if EITHER of these is true:

failed_requests >= 3

"/admin" is in their paths list.

If the IP triggers an alert, append a dictionary to alerts:

python
{
    "ip": ip,
    "failed_attempts": data["failed_requests"],
    "accessed_paths": data["paths"]
}
Step 5: The JSON Export
Export alerts to api_threats.json with indent=4.
"""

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