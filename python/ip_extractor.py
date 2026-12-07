import re

def extract_ips(text):
    """
    Extracts all IP addresses from the given text.

    Args:
        text (str): The input text containing potential IP addresses.
        """
    ip = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", text)
    return ip

sample_text = "The server 192.168.1.1 was attacked by 203.0.113.5 and 10.0.0.50"

print(extract_ips(sample_text))