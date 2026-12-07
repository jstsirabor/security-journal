import re

log_line = "Jan 12 08:15:03 server sshd: Failed password for admin from 203.0.113.9 port 22"

match = re.search(r"Failed password for (\w+) from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", log_line)
if match:
    username = match.group(1)
    ip = match.group(2)
    print(f"The username for {ip} is {username}")
else:
    print("No match found.")