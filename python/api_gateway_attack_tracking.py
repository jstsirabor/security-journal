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