"""
Create a new file called log_analyzer.py and a log file called auth.log.

Step 1: Create auth.log

bash
cat > auth.log << 'EOF'
Jan 12 08:15:03 server sshd: Failed password for admin from 203.0.113.9 port 22
Jan 12 08:15:04 server sshd: Failed password for root from 198.51.100.5 port 22
Jan 12 08:15:05 server sshd: Accepted password for guest from 10.0.0.15 port 22
Jan 12 08:15:06 server sshd: Failed password for oracle from 203.0.113.9 port 22
Jan 12 08:15:07 server sshd: Failed password for admin from 203.0.113.9 port 22
EOF
Step 2: Write log_analyzer.py

import re

Create an empty dictionary: attacker_counts = {}

Open auth.log and loop through each line.

Inside the loop, use re.search() with the pattern: r"Failed password for (\w+) from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"

The Defensive Check: if match:

If it matches, extract the IP using match.group(2).

Update attacker_counts using the dictionary counter idiom (.get(ip, 0) + 1).

Print attacker_counts.
"""

import re

attacker_counts = {}

with open("auth.log", "r") as log:
    for line in log:
        match = re.search(r"Failed password for (\w+) from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", line)
        if match:
            username = match.group(1)
            ip = match.group(2)
            attacker_counts[ip] = attacker_counts.get(ip, 0)+1
print(attacker_counts)