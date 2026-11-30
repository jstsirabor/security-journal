"""
The Scenario:
You need to audit all running processes and extract the ones running as root.

Phase 1: Bash

Run the ps aux command to see all processes.

Pipe it into awk to extract only the lines where the first column (USER) is root.

Hint: ps aux | awk '$1 == "root" {print $2, $11}' (This prints the PID and the command).

Save the output to a file called root_processes.txt.

Phase 2: Python
Write a script called process_audit.py.

Open root_processes.txt.

Loop through the lines.

Split each line into words (line.split()). The first word is the PID, the second word is the command.

Create an empty list called suspicious_commands = [].

If the command starts with /usr/sbin/ OR /usr/bin/, it is a normal system binary. Skip it (use continue).

If it does NOT start with those, append the command to suspicious_commands.

At the end, print "Suspicious root commands found:" and print the list.
"""

suspicious_commands = []

with open("root_processes.txt", "r") as process:
    for line in process:
        line = line.split()

        if line[1].startswith(tuple(["/usr/bin", "/usr/sbin"])):
            continue
        suspicious_commands.append(line[1])
    print(f"Suspicious commands found: {suspicious_commands}")