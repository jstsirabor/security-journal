import re
text = "The attacker IP is 10.0.0.5 and the second is 203.0.113.9. The server is at 192.168.1.50."

ip = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", text)
print(ip)