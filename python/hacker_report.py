"""
The Scenario:
You are investigating a compromised Web Server. You have a messy access log (hacker_access.log). You need to filter the log using Bash, parse it with Python, categorize the attacks, and generate a threat intelligence report.

Step 1: Create the log file
Run this in your terminal:

bash
cat > hacker_access.log << 'EOF'
2026-11-01 10:00:01 203.0.113.5 "GET /login.php?user=admin' OR '1'='1" 500
2026-11-01 10:00:02 203.0.113.5 "GET /.env" 404
2026-11-01 10:00:03 198.51.100.10 "GET /index.html" 200
2026-11-01 10:00:04 203.0.113.5 "GET /search?q=1 UNION SELECT password FROM users" 500
2026-11-01 10:00:05 10.0.0.15 "POST /admin/login" 401
2026-11-01 10:00:06 203.0.113.5 "GET /.git/config" 404
2026-11-01 10:00:07 198.51.100.10 "GET /api/users" 500
EOF
Your Mission:
Phase 1: The Bash Filter
Write a Bash pipeline that extracts ONLY the lines that have a 500 or a 404 status code. Save the output to filtered_attacks.txt.
(Hint: grep -E is your friend here. The status code is at the end of the line).

Phase 2: The Python Parser
Write a Python script called hacker_report.py.

Read filtered_attacks.txt.

For each line, split it into a list of words.

Extract the IP address (it's the 3rd item in the list, index 2).

Extract the Status Code (it's the last item in the list, index -1).

Extract the Payload/Path. The path is whatever is inside the double quotes. You can grab it by finding the item that starts with "GET or "POST and using .strip('"') to clean it. (Wait, the log has spaces inside the quotes! "GET /login.php?user=admin' OR '1'='1". You cannot just split by space! You must use .split('"') to isolate the payload, just like you did in Drill 10).

Phase 3: The Logic (Categorization)
Create a dictionary for each event:
{"ip": ip, "status": status, "attack_type": attack_type}

How do you determine the attack_type? You must use if/elif statements on the payload string:

If "UNION" or "SELECT" is in the payload, the attack type is "SQL Injection".

If ".env" or ".git" is in the payload, the attack type is "Secrets Discovery".

Otherwise, the attack type is "Generic Error".

Add all these event dictionaries to a list called incidents.

Phase 4: The Threat Intelligence

Create a dictionary called attacker_profiles.

Loop through incidents.

For each incident, if the IP is not in attacker_profiles, create a nested dictionary for it:
attacker_profiles[ip] = {"total_hits": 0, "attack_types": []}

Increment total_hits by 1.

Append the attack_type to the attack_types list (only if it's not already there, to avoid duplicates).

Phase 5: The JSON Export
Export the attacker_profiles dictionary to a file called threat_report.json with indent=4.


"""

import json # We import the json library to save the report at the end.

incidents = [] # We create an empty list called incidents. We will fill this with dictionaries.

# PHASE 1 & 2: Read and Parse
with open("filtered_attacks.txt", "r") as attacks: # Opens the file safely (and closes it automatically).
    for line in attacks: # Loops through the file one line at a time.
        line = line.strip() # Removes the hidden \n (newline) at the end of every line.
        if not line:    # A defensive check. If the line is blank/empty, it evaluates to False. not line becomes True, so we continue (skip to the next line). This prevents the script from crashing later.
            continue
            
        # Extract IP and Status by splitting on spaces
        words = line.split() # Chops the line into a list based on spaces.
        ip_address = words[2] # Grabs the 3rd item (Index 2). In the log 2026-11-01 10:00:01 203.0.113.5 ..., the IP is always the 3rd item.
        status_code = words[-1] # Grabs the very last item in the list (the status code).
        
        # Extract Payload by splitting on quotes
        quote_parts = line.split('"') # We can't use words (split by space) to get the payload, because the payload has spaces in it (e.g., "GET /login.php?user=admin' OR '1'='1"). line.split('"'): Instead, we split the line by the double quotes. The output is a list like [ '2026-11-01... ', 'GET /login.php...', ' 500' ].
        payload = quote_parts[1] # Grabs the second item (Index 1), which is exactly what was inside the quotes. This is brilliant string manipulation.
        
        # PHASE 3: Categorize
        if "UNION" in payload or "SELECT" in payload:
            attack_type = "SQL Injection"
        elif ".env" in payload or ".git" in payload:
            attack_type = "Secrets Discovery"
        else:
            attack_type = "Generic Error"
            
        # Create the event and add to list
        event = {"ip": ip_address, "status": status_code, "attack_type": attack_type}
        incidents.append(event) # Notice this is indented to be inside the for line in attacks: loop. If it were outside, we would only save the very last line.

# PHASE 4: Threat Intelligence
attacker_profiles = {}

for incident in incidents:
    ip = incident["ip"]
    attack = incident["attack_type"]
    
    # If we haven't seen this IP yet, create its profile
    if ip not in attacker_profiles:
        attacker_profiles[ip] = {"total_hits": 0, "attack_types": []}
        
    # Increment hits
    attacker_profiles[ip]["total_hits"] += 1
    
    # Add attack type to list (only if it's not already there to avoid duplicates)
    if attack not in attacker_profiles[ip]["attack_types"]:
        attacker_profiles[ip]["attack_types"].append(attack)

# PHASE 5: JSON Export
with open("threat_report.json", "w") as file:
    json.dump(attacker_profiles, file, indent=4)
    print("Threat report generated successfully!")