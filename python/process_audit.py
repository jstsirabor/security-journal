suspicious_commands = []

with open("root_processes.txt", "r") as process:
    for line in process:
        line = line.split()

        if line[1].startswith(tuple(["/usr/bin", "/usr/sbin"])):
            continue
        suspicious_commands.append(line[1])
    print(f"Suspicious commands found: {suspicious_commands}")