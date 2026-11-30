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