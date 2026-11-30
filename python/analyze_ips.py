"""
The Scenario:
You have a massive web server log file (access.log). You need to find out who the most aggressive attacker is.

In the real world, you wouldn't write a massive Python script to parse a 5GB log file (it would be too slow). You would use a fast Bash pipeline to extract the raw IPs into a text file, and then use Python to analyze that smaller file.

Phase 1: The Bash Extraction
Step 1: Create the log file. Run this in your terminal:

bash
cat > access.log << 'EOF'
Jan 10 10:00:01 sshd[1]: Failed password for root from 203.0.113.5 port 22
Jan 10 10:00:02 sshd[2]: Accepted password for guest from 10.0.0.15 port 22
Jan 10 10:00:03 sshd[3]: Failed password for admin from 192.168.1.50 port 22
Jan 10 10:00:04 sshd[4]: Failed password for root from 203.0.113.5 port 22
Jan 10 10:00:05 sshd[5]: Failed password for test from 198.51.100.10 port 22
Jan 10 10:00:06 sshd[6]: Failed password for root from 203.0.113.5 port 22
EOF
Step 2: Write a Bash pipeline that does exactly this:

Uses grep to filter for only lines containing "Failed".

Uses awk to find the word "from" and print the word immediately after it (the IP address).

Saves the output into a new file called failed_ips.txt.

(Hint: The pipeline should look like: grep ... | awk ... > failed_ips.txt)

Run the pipeline, then run cat failed_ips.txt in your terminal. It should just be a list of IPs, one per line.

Phase 2: The Python Analysis
Now, write a Python script called analyze_ips.py.

Your Task:

Open failed_ips.txt and read it line-by-line.

Create an empty dictionary called ip_counts = {}.

Loop through each line. Strip the newline (.strip()).

Use the Dictionary Counter Idiom to tally the IPs: ip_counts[ip] = ip_counts.get(ip, 0) + 1.

The Top Attacker Logic: Write a for loop to find the IP address with the highest count.

Hint: Create two variables before the loop: top_ip = "" and max_count = 0. Loop through the dictionary. If the current count is greater than max_count, update both variables.

Print exactly this: "The top attacker is [IP] with [count] failed attempts."
"""

ip_counts = {}

top_ip = ""
max_count = 0

with open("failed_ips.txt", "r") as ips:
    for ip in ips:
        ip = ip.strip()
        ip_counts[ip] = ip_counts.get(ip, 0) + 1

for key, value in ip_counts.items():
    if value > max_count:
        max_count = value
        top_ip = key    

print(f"The top attacker is {top_ip} with {max_count} failed attempts.")