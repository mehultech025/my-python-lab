import json
from datetime import date

# पहले company dict define करें
company = {
    "company_name": "Tech Solutions",
    "founded": 2010,
    "departments": [
        {
            "name": "IT",
            "budget": 200000,
            "employees": [
                {
                    "id": 1,
                    "name": "Ali Khan",
                    "age": 22,
                    "skills": ["Python", "SQL"],
                    "projects": [
                        {"title": "Data Migration", "deadline": str(date(2025, 12, 31))},
                        {"title": "AI Chatbot", "deadline": str(date(2026, 6, 30))}
                    ],
                    "salary": 50000,
                    "performance_rating": 3.8
                }
            ]
        }
    ]
}

# अब save करें
file_path = r"D:\project\practice_test\company_new_data.txt"
with open(file_path, "w") as f:
    data = json.dump(company, f, indent=4, sort_keys=True)
    data1 = json.dumps(company, indent=4, sort_keys=True)

print("File saved at:", file_path)
print("Data:", type(data))
print("Data1:", type(data1))
print(data1)



with open(file_path, "r") as f:
    company_data = json.load(f)

print(type(company_data))

data3 = json.loads(data1)
print(type(data3))