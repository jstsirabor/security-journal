import re

text = "The attacker used port 22 and port 443. The total is 465"

numbers = re.findall(r"\d", text)
print(numbers)