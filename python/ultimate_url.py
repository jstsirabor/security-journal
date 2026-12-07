import re

text = """
Check out http://example.com.
The API is at https://api.github.com/v3/users.
The attacker connected to http://192.168.1.50/login?user=admin.
Also, a secure local server at https://10.0.0.5:8080/admin.
"""

url = re.findall(r"https?://[\w\.-]+(?::\d+)?(?:/[\w\.-]*)*(?:\?[\w=&]*)*", text)
print(url)