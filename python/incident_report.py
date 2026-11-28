"""
Write a Python script called incident_report.py that does the following:
1. Creates an empty dictionary called attacker_counts = {} to hold the tallies.
2. Opens the server.log file and loops through it line by line.
3. Strips the newline characters.
4. The Logic Filter: Checks if the line contains the word "Failed". If it does not, use continue to skip to the next line.
5. The Extraction: If it is a failed line, use .split() to chop the line into words. The IP address is always the word after the word "from".
6. The Whitelist: If the IP address is "192.168.1.50" (our internal admin), skip it (don't count it).
7. The Tally: If it's a valid external IP, add it to the attacker_counts dictionary. If the IP is already in the dictionary, add 1 to its count. If it's not, create the key and set it to 1.
"""


attacker_counts = {}

with open("server.log", "r") as log:
    for line in log:
        line = line.strip()
        if "Failed" not in line:
            continue

        line_content = line.split()

        for index, word in enumerate(line_content):
            if word == "from":
                ip_address = line_content[index + 1]
                if ip_address == "192.168.1.50":
                    continue

                attacker_counts[ip_address] = attacker_counts.get(ip_address, 0) + 1

print(attacker_counts)