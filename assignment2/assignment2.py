import os
import csv
import traceback
import custom_module
from datetime import datetime

#Task 2
def read_employees():
    employees_dict = {}
    rows = []
    try:
        with open('../csv/employees.csv', 'r') as file:
            reader = csv.reader(file)
            for index, row in enumerate(reader):
                if index == 0:
                    employees_dict["fields"] = row
                else:
                    rows.append(row)
        employees_dict["rows"] = rows
        return employees_dict
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
        return {}
employees = read_employees()
print(employees)

#Task 3
def column_index(column_name):
    return employees["fields"].index(column_name)
employee_id_column = column_index("employee_id")

#Task 4
def first_name(row_number):
    first_name_column = column_index("first_name")
    return employees["rows"][row_number][first_name_column]

#Task 5
def employee_find(employee_id):
    def employee_match(row):
        return row[employee_id_column] == str(employee_id)
    matches = list(filter(employee_match, employees["rows"]))
    return matches

#Task 6
def employee_find_2(employee_id):
   matches = list(
       filter(
           lambda row: row[employee_id_column] == str(employee_id), employees["rows"])
   )
   return matches

#Task 7
def sort_by_last_name():
    last_name_column = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_column])
    return employees["rows"]
sort_by_last_name()
print(employees)

#Task 8
def employee_dict(row):
    result = {}
    for index, field in enumerate(employees["fields"]):
        if field != "employee_id":
            result[field] = row[index]
    return result

#Task 9
def all_employees_dict():
    result = {}
    for row in employees["rows"]:
        employee_id = row[employee_id_column]
        result[employee_id] = employee_dict(row)
    return result

#Task 10
def get_this_value():
    return os.getenv("THISVALUE")

#Task 11
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)
set_that_secret("Alakazam!")
print(custom_module.secret)

#Task 12
def read_minutes():
    minutes_dict1 = {}
    minutes_dict2 = {}
    rows1 = []
    rows2 = []
    try:
        with open('../csv/minutes1.csv', 'r') as file1:
            reader1 = csv.reader(file1)
            for index, row in enumerate(reader1):
                if index == 0:
                    minutes_dict1["fields"] = row
                else:
                    rows1.append(tuple(row))
        minutes_dict1["rows"] = rows1

        with open('../csv/minutes2.csv', 'r') as file2:
            reader2 = csv.reader(file2)
            for index, row in enumerate(reader2):
                if index == 0:
                    minutes_dict2["fields"] = row
                else:
                    rows2.append(tuple(row))
        minutes_dict2["rows"] = rows2

        return minutes_dict1, minutes_dict2
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
        return {}, {}
minutes1, minutes2 = read_minutes()
print(minutes1)
print(minutes2)

#Task 13
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    return set1.union(set2)
minutes_set = create_minutes_set()

#Task 14
def create_minutes_list():
    minutes_list_local = list(minutes_set)
    converted_list = (
        map(
            lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
            minutes_list_local
        )
    )
    return list(converted_list)
minutes_list = create_minutes_list()
print(minutes_list)

#Task 15
def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])
    converted_list = list(
        map(
            lambda x: (x[0], x[1].strftime("%B %d, %Y")),
            minutes_list
        )
    )
    with open('./minutes.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(minutes1["fields"])
        writer.writerows(converted_list)
    return converted_list
    write_sorted_list()
