import re

text = "Contact admin@company.com or visit http://192.168.1.50/login"

email = re.findall(r"[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}", text)
print(email)
url = re.findall(r"http[s]?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/\w+", text)
print(url)