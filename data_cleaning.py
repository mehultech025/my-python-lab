employees = [
    {"name": "Ali", "age": None, "dept": "IT", "salary": 50000},
    {"name": "", "age": 32, "dept": "IT", "salary": 50000},   # exact duplicate
    {"name": "Sara", "age": 30, "dept": "HR", "salary": 60000},
    {"name": "Sara", "age": 30, "dept": "HR", "salary": 62000},  # duplicate name but different salary
    {"name": "Tom", "age": 28, "dept": "IT", "salary": 55000},
    {"name": "Tom", "age": 28, "dept": "IT", "salary": 55000},   # exact duplicate
    {"name": "John", "age": 35, "dept": "Finance", "salary": 80000},
    {"name": "john", "age": 35, "dept": "Finance", "salary": 80000},  # same person, name case difference
    {"name": "Emma", "age": 40, "dept": "IT", "salary": 90000},
    {"name": "Zara", "age": 25, "dept": "HR", "salary": 45000},
    {"name": "Zara", "age": 25, "dept": "HR", "salary": 45000},  # exact duplicate
    {"name": "Mike", "age": None, "dept": "IT", "salary": 70000}, # missing age
    {"name": "Sana", "age": 29, "dept": None, "salary": 40000},   # missing department
]
# Remove exact same data and duplicates based on name (case insensitive)
# unique_employees = []
# seen_names = set()
# for emp in employees:
#     if emp["name"] not in seen_names and emp["age"] is not None and emp["dept"] is not None and emp["salary"] is not None:
#         unique_employees.append(emp)
#         seen_names.add(emp["name"])   
        
# print("Unique employee added:", unique_employees) 


unique_employees = []
unique_employees_list = []
seen = set()

for emp in employees:
    if emp["age"] and emp["dept"] and emp["salary"]:  # skip incomplete records
        # create a key with all values but case-insensitive name
        key = (emp["name"].lower(), emp["age"], emp["dept"], emp["salary"])
        print("key:", key)
        if key not in seen:
            unique_employees.append(emp)
            seen.add(key)
# print("Unique employees:", unique_employees)


# using lamda function
unique_employees_list = list({(emp["name"].lower(), emp["age"], emp["dept"], emp["salary"]): emp for emp in employees if emp['name'] and emp["age"] and emp["dept"] and emp["salary"]}.values())
highest_paid = max(employees, key=lambda e: e["salary"])
print("Unique employees:", unique_employees_list)
print("Highest paid employee:", highest_paid)

