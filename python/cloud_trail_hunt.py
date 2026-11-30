"""
You are a Cloud Security Engineer. You are analyzing a CloudTrail log (cloud_trail.log). Attackers are trying to perform destructive actions in AWS. You need to find IP addresses that have failed at least 2 times and generate a threat report.

Step 1: Create the log file
Run this in your terminal:

bash
cat > cloud_trail.log << 'EOF'
2026-11-20T10:00:00Z 198.51.100.10 AssumeRole user=admin status=Success
2026-11-20T10:05:00Z 203.0.113.5 DeleteBucket user=attacker status=Failed
2026-11-20T10:10:00Z 203.0.113.5 DeleteBucket user=attacker status=Failed
2026-11-20T10:15:00Z 198.51.100.10 AssumeRole user=admin status=Success
2026-11-20T10:20:00Z 203.0.113.5 CreateUser user=attacker status=Failed
2026-11-20T10:25:00Z 10.0.0.15 ListBuckets user=guest status=Success
EOF
Step 2: The Parsing Loop
Read cloud_trail.log line by line. (Don't forget to .strip() and check if not line:).
Use .split() to chop the line into words.

Extract the following for every line:

ip_address: Index 1 (the second word).

event: Index 2 (e.g., DeleteBucket).

user: Index 3 (e.g., user=attacker). (Note: You must remove the user= part. You can use .replace("user=", "") or .split("=")[1]).

status: Index 4 (e.g., status=Failed). (Note: You must remove the status= part. Same logic as above).

Step 3: The Aggregation (Nested Dictionaries)
Create an empty dictionary ip_stats = {}.

Loop through your parsed data. For every event, build the nested dictionary structure:

python
ip_stats[ip_address] = {"total_attempts": 0, "failed_attempts": 0, "events": []}
Increment total_attempts by 1 for every line.

If the status is "Failed", increment failed_attempts by 1.

Add the event to the events list (only if it's not already there).

Step 4: The Threat Filter (The Blocklist)
Create an empty list threat_actors = [].

Loop through ip_stats.items(). If an IP has failed_attempts >= 2, create a dictionary and append it to threat_actors:

python
{
    "ip": ip_address,
    "failed_count": data["failed_attempts"],
    "targeted_events": data["events"]
}
Step 5: The JSON Export
Create the final dictionary:

python
cloud_report = {
    "report_type": "CloudTrail Threat Hunt",
    "threat_actors": threat_actors
}
Export it to cloud_threat_report.json with indent=4.
"""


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