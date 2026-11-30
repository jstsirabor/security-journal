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

"""
# Change [] to set(). For massive lookups, always use a set(), not a list[].


hashes = set()
infected_files = []

with open("known_hashes.txt", "r") as malicious_hashes:
    for hash in malicious_hashes:
        hashes.add(hash.strip()) # Sets use .add() instead of .append()

with open("server_hashes.txt", "r") as server_hashes:
    for hash in server_hashes:
        hash = hash.strip()
        if hash in hashes:
            infected_files.append(hash)

print(f"Infected files found: {infected_files}")
"""