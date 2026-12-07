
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
    print("username:", data["username"])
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