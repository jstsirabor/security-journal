"""
The Scenario:
You are a sysadmin. You need to find all .log files in a specific directory, search them for the word "ERROR", and then use Python to summarize how many errors were found in each file.

Phase 1: Bash Setup
Run this in your terminal to create the environment:

bash
mkdir -p log_test
echo -e "ERROR: login failed\nINFO: user logged in" > log_test/app1.log
echo -e "INFO: system start\nINFO: system stop" > log_test/app2.log
echo -e "ERROR: database crash\nERROR: timeout" > log_test/app3.log
Phase 2: Bash Execution
Write a Bash pipeline that:

Uses find to locate all .log files inside log_test.

Uses xargs to pass those files to grep.

Uses grep -c "ERROR" to count the number of ERRORs in each file.

Saves the output to a file called error_counts.txt.

(Hint: find log_test -name "*.log" | xargs grep -c "ERROR" > error_counts.txt. Run this and look at the file).

Phase 3: Python Analysis
Write a Python script called error_summary.py.

Open error_counts.txt and loop through it.

The lines will look like log_test/app1.log:1. Use .split(":") to separate the filename and the count.

Create an empty dictionary called error_dict = {}.

Store the data in the dictionary: error_dict[filename] = int(count).

Print the dictionary.
"""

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