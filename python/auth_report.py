import json

report = []
try:
    ip_address = ""
    username = ""
    with open("auth_test.log", "r") as log:
        for line in log:
            line = line.strip('\n')
            if not line:
                continue
            line = line.split()
            
            if "Accepted" in line:
                status = "Accepted"
            elif "Failed" in line:
                status = "Failed"
            else:
                status = "Unknown"

            for index, word in enumerate(line):
                if word == "from":
                    ip_address = line[index + 1]
                    username = line[index - 1]
                    
            report_dict = {"Username": username, "ip": ip_address, "status": status}
            report.append(report_dict)

    # The analysis
    total_events = len(report)
    stats = {}
    for detail in report:
        ip = detail["ip"]
        status = detail["status"]
        username = detail["Username"]

        if ip not in stats:
            stats[ip] = {"total_attempts": 0, "failed_attempts": 0, "users": []}
        stats[ip]["total_attempts"] += 1
        if status != "Accepted":
            stats[ip]["failed_attempts"] += 1
        if username not in stats[ip]["users"]:
            stats[ip]["users"].append(username)

    report_list = []
    for attack_ip, data in stats.items():
        if data["failed_attempts"] >= 3:
            report = {
                "total_events": data["total_attempts"],
                "failed_attempts": data["failed_attempts"],
                "ip": attack_ip,
                "targeted_users": data["users"]
                }
            report_list.append(report)
                
    json_report = {
                    "events": total_events,
                    "report": "Authentication Threat Report",
                    "threats": report_list
                    }


    with open("auth_threat_report.json", "w") as file:
        json.dump(json_report, file, indent=4)
        print("File created successfully")
        
except FileNotFoundError:
    print("The file auth_test.log was not found.")


"""
import json

events = []

try:
    with open("auth_test.log", "r") as log:
        for line in log:
            line = line.strip()
            if not line:
                continue
            words = line.split()

            # reset on EVERY line so nothing carries over
            ip_address = ""
            username = ""
            for index, word in enumerate(words):
                if word == "from" and index > 0 and index + 1 < len(words):
                    ip_address = words[index + 1]
                    username = words[index - 1]
                    break

            if not ip_address:
                continue              # not a login event (no source IP)

            if "Accepted" in words:
                status = "Accepted"
            elif "Failed" in words or "Invalid" in words:
                status = "Failed"
            else:
                status = "Other"

            events.append({"ip": ip_address, "user": username, "status": status})
except FileNotFoundError:
    print("The file auth_test.log was not found.")
    raise SystemExit(1)

stats = {}
for event in events:
    ip = event["ip"]
    if ip not in stats:
        stats[ip] = {"total": 0, "failed": 0, "users": []}
    stats[ip]["total"] += 1
    if event["status"] == "Failed":
        stats[ip]["failed"] += 1
    if event["user"] not in stats[ip]["users"]:
        stats[ip]["users"].append(event["user"])

threats = []
for ip, data in stats.items():
    if data["failed"] >= 3:
        threats.append({
            "ip": ip,
            "total_events": data["total"],
            "failed_attempts": data["failed"],
            "targeted_users": data["users"],
        })

result = {
    "report": "Authentication Threat Report",
    "total_events": len(events),
    "failed_events": sum(1 for e in events if e["status"] == "Failed"),
    "threats": threats,
}

with open("auth_threat_report.json", "w") as f:
    json.dump(result, f, indent=4)
print("File created successfully")
"""