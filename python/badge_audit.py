import json

swipes = [
    {"emp_id": "101", "door": "Main Entrance"},
    {"emp_id": "102", "door": "Server Room"},
    {"emp_id": "101", "door": "Server Room"},
    {"emp_id": "103", "door": "Main Entrance"},
    {"emp_id": "101", "door": "Main Entrance"}
]

employee_stats = {}

for swipe in swipes:
    emp_id = swipe["emp_id"]
    door = swipe["door"]

    if emp_id not in employee_stats:
        employee_stats[emp_id] = {"total_swipes": 0, "doors_accessed": []}
    employee_stats[emp_id]["total_swipes"] += 1

    if door not in employee_stats[emp_id]["doors_accessed"]:
        employee_stats[emp_id]["doors_accessed"].append(door)

flagged_employees = []

for index, employee in employee_stats.items():
    if employee["total_swipes"] > 2:
        flag_dict = {
            "employee_id": index,
            "swipe_count": employee["total_swipes"],
            "visited_doors": employee["doors_accessed"]
            }
        flagged_employees.append(flag_dict)

audit_report = {
    "status": "AUDIT_COMPLETE",
    "flagged_employees": flagged_employees
}
with open("badge_audit.json", "w") as file:
    json.dump(audit_report, file, indent=4)
    print("Audit report saved")