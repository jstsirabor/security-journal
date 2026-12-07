"""
You are a SOC analyst. You need to automate the creation of a firewall blocklist. If an IP address fails to log in 3 or more times, your script must add them to a blocklist and track which usernames they were trying to guess.

Step 1: Create the log file
Run this in your terminal:

bash
cat > firewall_auth.log << 'EOF'
Jan 10 10:00:01 sshd[1]: Failed password for admin from 192.168.1.50 port 22
Jan 10 10:00:02 sshd[2]: Failed password for root from 203.0.113.5 port 22
Jan 10 10:00:03 sshd[3]: Accepted password for guest from 10.0.0.15 port 22
Jan 10 10:00:04 sshd[4]: Failed password for admin from 203.0.113.5 port 22
Jan 10 10:00:05 sshd[5]: Failed password for oracle from 198.51.100.10 port 22
Jan 10 10:00:06 sshd[6]: Failed password for root from 203.0.113.5 port 22
Jan 10 10:00:07 sshd[7]: Failed password for test from 198.51.100.10 port 22
Jan 10 10:00:08 sshd[8]: Failed password for admin from 203.0.113.5 port 22
EOF
Your Mission: firewall_blocker.py
Write a Python script that does exactly this:

Parse the Log: Read firewall_auth.log. You only care about lines containing "Failed".

Extract Data: Extract the ip_address and the username (the word right after "for"). (Remember: the IP is after "from", the user is after "for").

Aggregate the Data: Create a dictionary to track the data. The structure for each IP should look like this:

python
attacker_data["203.0.113.5"] = {"count": 0, "users": []}
Increment the count for every failure.
Add the username to the users list (only if it's not already in the list to avoid duplicates).

The Firewall Logic: Create an empty list called blocklist = []. Loop through your attacker_data dictionary. If an IP has a count of 3 or higher, add a dictionary to the blocklist list in this exact format:

python
{"ip": "203.0.113.5", "failed_attempts": 3, "targeted_users": ["admin", "root"]}
The JSON Export: Create a final dictionary:

python
firewall_report = {
    "action": "BLOCK",
    "blocked_ips": blocklist
}
Export this to firewall_blocklist.json with indent=4.

No mercy. Go.
"""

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
        blockdict = {"ip": ip, "failed_attempts": data["count"], "targeted_users": data["users"]}
        blocklist.append(blockdict)

firewall_report = {
    "action": "BLOCK",
    "blocked_ips": blocklist
}

with open("firewall_blocklist.json", "w") as file:
    json.dump(firewall_report, file, indent=4)
    print("file created sucesfully")