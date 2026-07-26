
import csv
import os
import traceback
from datetime import datetime
import custom_module

# Task 2: Read a CSV File
def read_employees():
    employees_dict = {"fields": [], "rows": []}
    try:
        with open("../csv/employees.csv", mode="r", newline="") as file:
            reader = csv.reader(file)
            rows = list(reader)
            if rows:
                employees_dict["fields"] = rows[0]
                employees_dict["rows"] = rows[1:]
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}'
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
        exit(1)

    return employees_dict

employees = read_employees()
print("Employees Dict:", employees)

# Task 3: Find the Column Index
def column_index(col_name):
    return employees["fields"].index(col_name)

employee_id_column = column_index("employee_id")

# Task 4: Find the Employee First Name
def first_name(row_num):
    idx = column_index("first_name")
    return employees["rows"][row_num][idx]

# Task 5: Find the Employee: Function in a Function
def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches = list(filter(employee_match, employees["rows"]))
    return matches

# Task 6: Find the Employee with a Lambda
def employee_find_2(employee_id):
    matches = list(
        filter(
            lambda row: int(row[employee_id_column]) == employee_id,
            employees["rows"],
        )
    )
    return matches

# Task 7: Sort the Rows by last_name Using a Lambda
def sort_by_last_name():
    last_name_idx = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_idx])
    return employees["rows"]

sort_by_last_name()
print("Sorted Employees Dict:", employees)

# Task 8: Create a dict for an Employee
def employee_dict(row):
    emp_dict = {}
    for header, value in zip(employees["fields"], row):
        if header != "employee_id":
            emp_dict[header] = value
    return emp_dict

if employees["rows"]:
    print("Sample Employee Dict:", employee_dict(employees["rows"][0]))

# Task 9: A dict of dicts, for All Employees
def all_employees_dict():
    result = {}
    id_idx = column_index("employee_id")
    for row in employees["rows"]:
        emp_id = row[id_idx]
        result[emp_id] = employee_dict(row)
    return result

print("All Employees Dict:", all_employees_dict())

# Task 10: Use the os Module
def get_this_value():
    return os.getenv("THISVALUE")

# Task 11: Creating Your Own Module
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)

set_that_secret("top secret value")
print("Updated Custom Module Secret:", custom_module.secret)

# Task 12: Read minutes1.csv and minutes2.csv
def _read_single_minutes(filepath):
    minutes_dict = {"fields": [], "rows": []}
    with open(filepath, mode="r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)
        if rows:
            minutes_dict["fields"] = rows[0]
            # Convert rows to tuples so they can be added to sets later
            minutes_dict["rows"] = [tuple(r) for r in rows[1:]]
    return minutes_dict

def read_minutes():
    # Read specifically from the parent ../csv/ directory
    m1 = _read_single_minutes("../csv/minutes1.csv")
    m2 = _read_single_minutes("../csv/minutes2.csv")
    return m1, m2

minutes1, minutes2 = read_minutes()

# Task 13: Create minutes_set
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    return set1.union(set2)

minutes_set = create_minutes_set()

# Task 14: Convert to datetime
def create_minutes_list():
    raw_list = list(minutes_set)
    converted_list = list(
        map(
            lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
            raw_list,
        )
    )
    return converted_list

minutes_list = create_minutes_list()

# Task 15: Write Out Sorted List
def write_sorted_list():
    global minutes_list
    minutes_list.sort(key=lambda x: x[1])

    formatted_list = list(
        map(
            lambda x: (x[0], datetime.strftime(x[1], "%B %d, %Y")),
            minutes_list,
        )
    )

    # Write out to local ./minutes.csv inside assignment2/
    with open("./minutes.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(minutes1["fields"])
        writer.writerows(formatted_list)

    return formatted_list

write_sorted_list()