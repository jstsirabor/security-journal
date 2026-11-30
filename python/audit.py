"""
The Scenario:
You are auditing a server for world-writable files (files that anyone can edit). This is a massive security risk.

Phase 1: Bash

Create a directory structure in your terminal:

bash
mkdir -p audit_test
touch audit_test/file1.txt
touch audit_test/file2.txt
chmod 777 audit_test/file1.txt
chmod 644 audit_test/file2.txt
Use the find command to locate all files in audit_test that have world-writable permissions.
(Hint: find audit_test -type f -perm -002)

Save the output to a file called world_writable.txt.

Phase 2: Python
Write a script called audit.py.

Open world_writable.txt and read the lines.

For every line, print exactly: "[WARNING] World-writable file found: [filename]"

Keep a running total. At the end, print: "Audit complete. Found [count] vulnerable files."
"""

total = 0
with open("world_writable.txt", "r") as txts:
    for txt in txts:
        txt = txt.strip()
        print(f"WARNING: World-writable file found: {txt}")
        total += 1
    print(f"Audit complete. Found {total} vulnerable files")