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