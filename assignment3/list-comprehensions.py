
# Task 3: List Comprehensions Practice
import csv

if __name__ == "__main__":
    print("Executing Task 3...")

    with open("../csv/employees.csv", mode="r", newline="") as file:
        reader = csv.reader(file)
        data = list(reader)

    employee_names = [f"{row[1]} {row[2]}" for row in data[1:]]
    print("All Employee Names:")
    print(employee_names)

    names_with_e = [name for name in employee_names if "e" in name.lower()]
    print("\nEmployee Names containing 'e':")
    print(names_with_e)