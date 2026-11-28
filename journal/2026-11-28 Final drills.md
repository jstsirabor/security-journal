## Date: 2026-11-28

### What I tried
- to get the key of dictionary named ip_counts while looping, we can use the ip_counts.keys()
- to get the key values of dictionary named ip_counts while looping, we can use the ip_counts.values()
- to get the key and values of dictionary named ip_counts while looping, we can use the ip_counts.items(): for key, value in ip_counts.items()
- `grep "Failed" access.log | awk '{for(i=1;i<=NF;i++) if($i=="from") print $(i+1)}' > failed_ips.txt`
```
top_ip = ""
max_count = 0

for key, value in ip_counts.items():
    if value > max_count:
        max_count = value
        top_ip = key  # <--- Use the variable you created

print(f"The top attacker is {top_ip} with {max_count} failed attempts.")
```

### What broke
-

### What I learned
- Use bash for the heavy lifting of filtering raw textand python for the complex logic and reporting.
- In the real world, you wouldn't write a massive Python script to parse a 5GB log file (it would be too slow). You would use a fast Bash pipeline to extract the raw IPs into a text file, and then use Python to analyze that smaller file.
- 

### Commands/code worth remembering
```code

```

### Questions for later
-