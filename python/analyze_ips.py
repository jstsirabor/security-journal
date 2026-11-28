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
        ip = key    
        count = max_count

print(f"The top attacker is {ip} with {count} failed attempts.")