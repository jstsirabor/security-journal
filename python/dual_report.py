"""
You are a SOC Analyst. You have an Apache web log. You need to identify who is attacking you, and what specific pages they are targeting, so you can block the IPs and patch the vulnerable URLs.

Step 1: Create the log file
Run this in your terminal:

bash
cat > apache_threat.log << 'EOF'
192.168.1.5 - - [10/Nov/2026] "GET /index.html HTTP/1.1" 200
203.0.113.5 - - [10/Nov/2026] "GET /admin.php HTTP/1.1" 404
198.51.100.10 - - [10/Nov/2026] "POST /login.php HTTP/1.1" 500
203.0.113.5 - - [10/Nov/2026] "GET /backup.sql HTTP/1.1" 404
10.0.0.15 - - [10/Nov/2026] "GET /images/logo.png HTTP/1.1" 200
203.0.113.5 - - [10/Nov/2026] "POST /admin.php HTTP/1.1" 500
EOF
Your Mission: dual_report.py
Phase 1: The Bash Filter (Optional but Top 1%)
You can just read the whole file in Python, but for Top 1% speed, you can write a Bash pipeline to filter out anything that has a status code of 200 (because 200 means success, we only want errors). Save it to errors.log.
(Hint: grep -v "200" apache_threat.log > errors.log)

Phase 2: The Parsing Loop
Read errors.log (or apache_threat.log). Loop through the lines.

Extract the IP address (index 0).

Extract the Status Code (second to last word, index -2).

Extract the Path (the word right after "GET or "POST). (Hint: You must use .split('"') to isolate the payload because it contains spaces, then .split() the payload to get the specific path).

Phase 3: The Dual Aggregation (The Hard Part)
Create TWO empty dictionaries:

ip_stats = {}

path_stats = {}

For every line you parse, update both dictionaries using the nested dictionary logic from Drill 17.

The ip_stats dictionary structure:

python
ip_stats[ip] = {"total_requests": 0, "error_count": 0}
The path_stats dictionary structure:

python
path_stats[path] = {"total_requests": 0, "error_count": 0}
(Note: Since we filtered out 200 responses, total_requests will equal error_count in this specific drill, but this structure allows you to handle mixed logs in the future).

Phase 4: The JSON Export
Create a final dictionary:

python
final_report = {
    "attackers": ip_stats,
    "targeted_paths": path_stats
}
Export this to dual_threat_report.json with indent=4.
"""

import json

report = []
# The parsing loop (Extraction)
with open("errors.log", "r") as error:
    for line in error:
        line = line.strip()

        if not line: # If there's nothing in the line
            continue

        # Extracting the Ip address
        words = line.split() # spliting by spaces
        ip_address = words[0] # getting the ip address from each line
        status_code = words[-1]

        # Extracting the path
        quoted_words = line.split('"')
        requested_parts = quoted_words[1].split()
        path = requested_parts[1]

        store = {"ip": ip_address, "status": status_code, "path": path} # Create a dictionary to store the ip,status code and path for use later
        report.append(store) # put the dictionary in a list so we can call on the values later
# The Dual Aggregation

ip_stats = {}
path_stats = {}

for result in report:
    ip = result["ip"]
    status = result["status"]
    path = result["path"]

    if ip not in ip_stats:
        ip_stats[ip] = {"total_requests": 0, "error_count": 0}
    ip_stats[ip]["total_requests"] += 1
    ip_stats[ip]["error_count"] += 1

    if path not in path_stats:
        path_stats[path] = {"total_requests": 0, "error_count": 0}
    path_stats[path]["total_requests"] += 1
    path_stats[path]["error_count"] += 1

final_report = {
    "attackers": ip_stats,
    "targeted_paths": path_stats
}

with open("dual_threat_report.json", "w") as file:
    json.dump(final_report, file, indent=4)
    print("File created sucessfully")