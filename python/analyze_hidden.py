"""
The Scenario:
You have an Apache web server log file (apache.log). You want to find out which IP addresses are trying to access hidden files (like /.env or /.git).

Step 1: Create the log file

bash
cat > apache.log << 'EOF'
10.0.0.5 - - "GET /index.html" 200
203.0.113.5 - - "GET /.env" 403
203.0.113.5 - - "GET /.git/config" 404
198.51.100.10 - - "GET /images/logo.png" 200
203.0.113.5 - - "GET /admin.php" 404
EOF
Your Mission:

Phase 1: Bash
Write a Bash pipeline that extracts only the IP addresses of the lines that contain .env OR .git.
(Hint: Use grep -E "\.env|\.git" to search for either string, then use awk '{print $1}' to grab the first column).
Save the output to a file called hidden_file_ips.txt.

Phase 2: Python
Write a Python script called analyze_hidden.py.

Open hidden_file_ips.txt.

Loop through the lines (remember to .strip()!).

Print exactly: "Attacker detected: [IP]" for each line.

Count the total number of hits and print: "Total hidden file hits: [count]".
"""

ip_count = {}
count = 0

with open("hidden_file_ips.txt", "r") as hidden_ips:
    for ip in hidden_ips:
        ip = ip.strip()
        print(f"Attacker detected: {ip}")

        ip_count[ip] = ip_count.get(ip, 0) + 1

    for ip, value in ip_count.items():
        count = count + value
print(f"Total hidden file hits: {count}")

"""
count = 0

with open("hidden_file_ips.txt", "r") as hidden_ips:
    for ip in hidden_ips:
        ip = ip.strip()
        print(f"Attacker detected: {ip}")
        count += 1

print(f"Total hidden file hits: {count}")

"""