## Date: 2026-11-28

### What I tried
- to get the key of dictionary named ip_counts while looping, we can use the ip_counts.keys()
- to get the key values of dictionary named ip_counts while looping, we can use the ip_counts.values()
- to get the key and values of dictionary named ip_counts while looping, we can use the ip_counts.items(): for key, value in ip_counts.items()
- `grep "Failed" access.log | awk '{for(i=1;i<=NF;i++) if($i=="from") print $(i+1)}' > failed_ips.txt`
```python
top_ip = ""
max_count = 0

for key, value in ip_counts.items():
    if value > max_count:
        max_count = value
        top_ip = key  # <--- Use the variable you created

print(f"The top attacker is {top_ip} with {max_count} failed attempts.")
```
- I can use grep `'\.env' apache.log` to extract lines containing .env however if i want to extract more than one value from lines, I have to use `grep -E "\.env||\.git" apache.log` 
```python
darkhand@darkhand:~/Documents/Tech/Emperor's_Second_Brain/security-journal/python$ grep -E "\.env|\.git" apache.log | awk '{print $1}' > hidden_file_ips.txt
-----------------------------------------------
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
------------------------------------------------------
darkhand@darkhand:~/Documents/Tech/Emperor's_Second_Brain/security-journal/python$ /usr/bin/python3 "/home/darkhand/Documents/Tech/Emperor's_Second_Brain/security-journal/python/analyze_hidden.py"
Attacker detected: 203.0.113.5
Attacker detected: 203.0.113.5
Total hidden file hits: 2
```
---

```python
darkhand@darkhand:~/Documents/Tech/Emperor's_Second_Brain/security-journal/python$ find audit_test -type f -perm -002 > world_writable.txt
---------------------------------------------------------
total = 0
with open("world_writable.txt", "r") as txts:
    for txt in txts:
        txt = txt.strip()
        print(f"WARNING: World-writable file found: {txt}")
        total += 1
    print(f"Audit complete. Found {total} vulnerable files")
---------------------------------------------------------------
darkhand@darkhand:~/Documents/Tech/Emperor's_Second_Brain/security-journal/python$ /usr/bin/python3 "/home/darkhand/Documents/Tech/Emperor's_Second_Brain/security-journal/python/audit.py"
WARNING: World-writable file found: audit_test/file1.txt
Audit complete. Found 1 vulnerable files
```
- `if line[1].startswith(tuple(["/usr/bin", "/usr/sbin"]))`: Most beginners would write `if line[1].startswith("/usr/bin") or line[1].startswith("/usr/sbin"):`. By converting the list to a `tuple`, you can pass multiple prefixes directly to `.startswith()`. That is a high-level, professional Python move.
```python
suspicious_commands = []

with open("root_processes.txt", "r") as process:
    for line in process:
        line = line.split()
        
        if not line:
            continue

        if line[1].startswith(tuple(["/usr/bin", "/usr/sbin"])):
            continue
            
        suspicious_commands.append(line[1])

print("Suspicious root commands found:")
print(suspicious_commands)
```

---
```python
"""
The Scenario:
You suspect a server is infected with malware. You have a list of known malicious file hashes, and a list of all file hashes on the server. You need to find the overlap.

Phase 1: Bash

Create two files in your terminal:

bash
cat > known_hashes.txt << 'EOF'
abc123
def456
EOF

cat > server_hashes.txt << 'EOF'
111aaa
abc123
222bbb
def456
333ccc
EOF
Phase 2: Python
Write a script called hash_checker.py.

Open known_hashes.txt and read all lines into a list called malicious_hashes. Strip the newlines.

Create an empty list called infected_files = [].

Open server_hashes.txt and loop through each line.

Strip the newline from the line.

Check if the line is in malicious_hashes (using the in operator).

If it is, append it to infected_files.

Print exactly: "Infected files found: [infected_files]"
"""

hashes = []
infected_files = []

with open("known_hashes.txt", "r") as malicious_hashes:
    for hash in malicious_hashes:
        hash = hash.strip('\n')
        hashes.append(hash)

with open("server_hashes.txt", "r") as server_hashes:
    for hash in server_hashes:
        hash = hash.strip('\n')
        if hash in hashes:
            infected_files.append(hash)

print(f"Infected files found: {infected_files}")
---------------------------------------------
darkhand@darkhand:~/Documents/Tech/Emperor's_Second_Brain/security-journal/python$ /usr/bin/python3 "/home/darkhand/Documents/Tech/Emperor's_Second_Brain/security-journal/python/hash_checker.py"
Infected files found: ['abc123', 'def456']
```
- **The Problem (Big O Notation):**  
	When you write `if hash in hashes:` and `hashes` is a **List**, Python has to check the first item, then the second, then the third... all the way down. If you have 50,000 hashes, it does 50,000 checks. This is called **O(N)** time complexity (slow).
		**The Fix (Sets):**  
		In Python, a **Set** is like a list, but it is unordered and cannot have duplicates. The magic of a Set is that lookups are **O(1)** (instant). It uses a hash table under the hood.
		If you change your list to a set: `hashes = set()`, you can check `if hash in hashes:` in **one single step**, regardless of whether there are 10 hashes or 10 million hashes.
	For massive lookups, always use a set(), not a list[]
---

```python
error_dict = {}

with open("error_counts.txt", "r") as error_counts:
    for error in error_counts:
        error = error.strip()
        error = error.split(":")

        error_dict[error[0]] = int(error[1])
print(error_dict)

# The Top 1% way to find the max value in a dictionary
worst_file = max(error_dict, key=error_dict.get)
print(f"The file with the most errors is: {worst_file} ({error_dict[worst_file]} errors)")
--------------------------------------
ournal/python$ /usr/bin/python3 "/home/darkhand/Documents/Tech/Emperor's_Second_Brain/security-journal/python/error_summary.py"
{'log_test/app1.log': 1, 'log_test/app2.log': 0, 'log_test/app3.log': 2}
The file with the most errors is: log_test/app3.log (2 errors)
```

---
```python
import json

incidents = []

# PHASE 1 & 2: Read and Parse
with open("filtered_attacks.txt", "r") as attacks:
    for line in attacks:
        line = line.strip()
        if not line:
            continue
            
        # Extract IP and Status by splitting on spaces
        words = line.split()
        ip_address = words[2]
        status_code = words[-1]
        
        # Extract Payload by splitting on quotes
        quote_parts = line.split('"')
        payload = quote_parts[1]
        
        # PHASE 3: Categorize
        if "UNION" in payload or "SELECT" in payload:
            attack_type = "SQL Injection"
        elif ".env" in payload or ".git" in payload:
            attack_type = "Secrets Discovery"
        else:
            attack_type = "Generic Error"
            
        # Create the event and add to list
        event = {"ip": ip_address, "status": status_code, "attack_type": attack_type}
        incidents.append(event)

# PHASE 4: Threat Intelligence
attacker_profiles = {}

for incident in incidents:
    ip = incident["ip"]
    attack = incident["attack_type"]
    
    # If we haven't seen this IP yet, create its profile
    if ip not in attacker_profiles:
        attacker_profiles[ip] = {"total_hits": 0, "attack_types": []}
        
    # Increment hits
    attacker_profiles[ip]["total_hits"] += 1
    
    # Add attack type to list (only if it's not already there to avoid duplicates)
    if attack not in attacker_profiles[ip]["attack_types"]:
        attacker_profiles[ip]["attack_types"].append(attack)

# PHASE 5: JSON Export
with open("threat_report.json", "w") as file:
    json.dump(attacker_profiles, file, indent=4)
    print("Threat report generated successfully!")
```
### What broke
-

### What I learned
- Use bash for the heavy lifting of filtering raw textand python for the complex logic and reporting.
- In the real world, you wouldn't write a massive Python script to parse a 5GB log file (it would be too slow). You would use a fast Bash pipeline to extract the raw IPs into a text file, and then use Python to analyze that smaller file.
-  Why can't you just use `777`? Why did I give you the weird `-002`?
	- #### The Permission Math
		- **Owner** (first digit)
		- **Group** (second digit)  
		- **Others** (third digit)  
	`7` = Read (4) + Write (2) + Execute (1) = `rwx`  
	`6` = Read (4) + Write (2) = `rw-`  
	`4` = Read (4) = `r--`
	Why `find -perm 777` is dangerous (It misses things)
		If you use `find -perm 777`, you are telling Linux: _"Only show me files that are EXACTLY Read, Write, and Execute for Owner, Group, AND Others."_
		But what if an attacker changes a file's permissions to **`666`** (`rw-rw-rw-`)?
		- It is still **world-writable** (anyone can edit it).  
		- But it is _not_ executable.
		- Therefore, `find -perm 777` will **skip it completely**.
	What if a file is **`646`** (`rw-r--rw-`)?
		- Owner can read/write. Group can read. Others can read/write.
		- It is still **world-writable**.
		- But it is _not_ 777, so `find -perm 777` misses it.
	Why `find -perm -002` is the Top 1% way
		The `-002` is a **mask**. It means "At least these bits must be set."
		- `0` = We don't care about the Owner.
		- `0` = We don't care about the Group.
		- `2` = We **ONLY** care that the "Write" bit is set for Others.
		By running `find -perm -002`, you are telling Linux: _"I don't care if it's 777, 666, 646, or 702. If the 'Others' write bit is turned on, I want to see it."_
	**The Security Lesson:**  
		When you are hunting for vulnerabilities, you don't care about the _exact_ permission. You care about the _presence_ of a dangerous permission. `777` is just one flavor of dangerous. `-002` catches all of them.
	- **The Risk:** If "Others" has write access (`2`), **any low-level user or compromised account on the machine can alter that file**. If it's a system script or configuration file, an attacker can inject malicious code into it and take over the system.
	- **Why the `-` (dash) matters:** Putting a `-` in front of `002` tells Linux _"at least this bit must be turned on."_ Because `7` (`4+2+1`), `6` (`4+2`), and `3` (`2+1`) all contain the number `2`, `-002` automatically catches all of them.

| Command    | Who It Checks          | What It Finds                              | Security Verdict                                                                                                                                                      |
| ---------- | ---------------------- | ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`-200`** | **Owner** (1st digit)  | Files the **owner** can edit.              | **Useless for hunting:** Almost every file on Linux is writable by its own creator/owner (`644`, `755`, `600`). This will return nearly every file on the computer.   |
| **`-020`** | **Group** (2nd digit)  | Files the **assigned group** can edit.     | **Situational:** Only dangerous if _you_ happen to belong to that specific group (e.g., `developers` or `docker`). Otherwise, regular attackers aren't in that group. |
| **`-002`** | **Others** (3rd digit) | Files **everyone** on the system can edit. | **Critical vulnerability:** "Others" includes _every_ user on the machine—even low-level guest accounts or compromised web services.                                  |

---

- `max(error_dict, key=error_dict.get)` is great, but it fails on an empty dictionary. Guard that case first.
- `grep -c` prints `0` for an existing file with no matches, but its exit status is still non-zero when there are no matches. Output and exit status are different signals.
- `find -perm -002` correctly finds items with the “others write” bit set. Still, world-writable is a finding to investigate, not automatic malware; `/tmp` is intentionally world-writable with the sticky bit.
- `/usr/bin` and `/usr/sbin` paths are normal. A root process outside them is a lead, not proof of compromise. Compare against a known baseline and context.
- A known-malware hash match is strong evidence, but normalize hash format and confirm the source/quality of the threat feed.
- For real filenames, avoid plain `find | xargs`: use `find ... -print0 | xargs -0 ...` or `find ... -exec ... {} +`. Filenames can contain spaces, newlines, and colons.
- In a controlled output format, `rsplit(":", 1)` is safer than `split(":")` for separating a filename from a final numeric count.
- Never “destroy” a file merely because it contains errors or looks suspicious. Preserve evidence, validate the finding, then follow an authorized containment/remediation process.
```
bash

grep -E "500|404" hacker_access.log > filtered_attacks.txt

- `grep -E`: The `-E` flag allows us to use Extended Regular Expressions.
- `"500|404"`: The `|` means "OR". So this means "find lines with 500 OR 404".
- `hacker_access.log`: The input file.
- `> filtered_attacks.txt`: Redirects the output into a new file. Now, Python only has to process the 5 lines we care about, instead of the whole file.
```

### Commands/code worth remembering
```code

```

### Questions for later
-