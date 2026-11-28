"""
The Scenario:
You are an Incident Responder. You have a messy SSH log file (final_auth.log). You need to extract the data, analyze the threats, and generate a final JSON report for your boss.

The Mission:
Write a Python script (final_report.py) that does this in three distinct phases:

Phase 1: The Extraction (File I/O)

Read final_auth.log.

Loop through the file line-by-line.

Split the line into words.

Use enumerate() to find the word "from" (the next word is the IP) and "for" (the next word is the User).

Determine the status by checking if "Failed" in line:.

Store each event as a dictionary {"ip": ip, "user": user, "status": status} inside a list called events.

Phase 2: The Analysis (Dictionaries & Logic)

Create an empty dictionary attacker_counts = {}.

Loop through events.

If the event's status is "Failed", extract the "ip" and use the dictionary counter idiom (.get(ip, 0) + 1) to tally the attacks.

Phase 3: The Export (JSON)

Create a final dictionary called report:

python
report = {
    "total_events": len(events),
    "unique_attackers": len(attacker_counts),
    "attacker_details": attacker_counts
}
Use json.dump() to write report to final_report.json with indent=4.
"""

import json

events = []
with open("final_auth.log", "r") as log:
    for line in log:
        line = line.strip()
        words = line.split()

        ip=""
        user =""

        for index, word in enumerate(words):
            if word == "from":
                ip = words[index + 1]
            if word == "for":
                user = words[index + 1]
        
        if "Failed" in line: 
            status = "Failed" 
        else: 
            status = "Accepted"

        event_dict = {"ip": ip, "user": user, "status": status}
        events.append(event_dict)
print(events)

attacker_counts = {}
for event in events:
    if event["status"] == "Failed":
        ip_address = event["ip"]
        attacker_counts[ip_address] = attacker_counts.get(ip_address, 0) + 1
print(attacker_counts)


report = {
    "total_events": len(events),
    "unique_attackers": len(attacker_counts),
    "attacker_details": attacker_counts
}

with open("fnal_report.json", "w") as file:
    json.dump(report, file, indent=4)
    print("Final JSON report generated successfully!")