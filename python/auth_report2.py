"""
Drill 23: The Final Validation (The 45-Minute Gate)
The Rules:

Time limit: 45 minutes.

No notes, no ChatGPT, no Claude, no hints from me.

Goal: Prove you can write defensive loops.

Step 1: Create the fresh log file (auth_test2.log)

text
Jan 12 08:15:03 server sshd: Failed password for root from 203.0.113.9 port 22
Jan 12 08:15:04 server sshd: Failed password for admin from 203.0.113.9 port 22

Jan 12 08:15:06 server sshd: Accepted password for justus from 10.0.0.15 port 22
Jan 12 08:15:08 server sshd: Invalid user admin from 198.51.100.5 port 22
Jan 12 08:15:09 server sshd: Failed password for FailedUser from 203.0.113.9 port 22
Jan 12 08:15:10 server sshd: Failed password for oracle from 198.51.100.5 port 22
Jan 12 08:15:11 server sshd: Accepted password for guest from 10.0.0.20 port 22
Jan 12 08:15:12 server sshd: Failed password for admin from 203.0.113.9 port 22
Jan 12 08:15:13 server sshd: Failed password for postgres from 198.51.100.5 port 22
Jan 12 08:15:14 server sshd: Failed password for root from 203.0.113.9 port 22
Step 2: Write auth_report2.py
Your script must do the following:

Read the file.

Ignore blank lines (use if not line: continue).

Reset ip_address and username to "" inside the loop on every iteration.

Extract the IP and User. (Hint: Use the safe enumerate logic to check that "from" is not at the start or end of the list).

Classify status as "Accepted", "Failed", or "Invalid". (Hint: Check the words list, not the raw line string).

Build the events list.

Print the events list so I can see it.

Build the stats dictionary.

Filter for IPs with 3 or more failures.

Output the final JSON to auth_threat_report2.json with indent=4.

Step 3: The Hand Count
Before you run the code, tell me what the expected output should be based on your manual reading of the log. (e.g., "IP X should have Y failures, and the total events should be Z").

"""
import json


try:
    line_part_list = []
    with open("auth_test2.log", "r") as log:
        for line in log:
            line = line.strip()
            if not line:
                continue

            ip_address = ""
            username = ""

            line_parts = line.split(" ")   

            for index, part in enumerate(line_parts):
                if part == "from" and index > 0 and index + 1 < len(line_parts):
                    ip_address = line_parts[index + 1]
                    username = line_parts[index - 1]

                    if "Accepted" in line_parts:
                        status = "Accepted"
                    elif "Failed" in line_parts or "Invalid" in line_parts:
                        status = "Failed"
                    else:
                        status = "Unknown" 
                    line_dict = {"username": username, "ip_address": ip_address, "status": status}
                    line_part_list.append(line_dict)
except FileNotFoundError:
    print("File not found. Please check the file path and try again.")
    raise(SystemExit(1))

events = []
for line_dict in line_part_list:
    username = line_dict["username"]
    ip_address = line_dict["ip_address"]
    status = line_dict["status"]

    if not username or not ip_address:
        continue
    event = {
        "username": username,
        "ip_address": ip_address,
        "status": status
    }
    events.append(event)
print(events)

stat = {}
for event in events:
    if event["ip_address"] not in stat:
        stat[event["ip_address"]] = {"ip_address": event["ip_address"], "username": [], "count": 0, "Accepted": 0, "Failed": 0}
    stat[event["ip_address"]]["count"] += 1
    if event["username"] not in stat[event["ip_address"]]["username"]:
        stat[event["ip_address"]]["username"].append(event["username"])
    if event["status"] == "Failed":
        stat[event["ip_address"]]["Failed"] += 1
    elif event["status"] == "Invalid":
        stat[event["ip_address"]]["Failed"] += 1
    elif event["status"] == "Accepted":
        stat[event["ip_address"]]["Accepted"] += 1
print(stat)

json_data_list = []
for ip_address, data in stat.items():
    if data["Failed"] >= 3:
        json_data = {
            "username": data["username"],
            "ip_address": data["ip_address"],
            "count": data["count"],
            "Accepted": data["Accepted"],
            "Failed": data["Failed"]
        }
        json_data_list.append(json_data)

json_export = {
    "report": "Authentication Report for failed Ips",
    "data": json_data_list
}

with open("auth_threat_report2.json", "w") as json_file:
    json.dump(json_export, json_file, indent=4)
    print("JSON file created successfully.")