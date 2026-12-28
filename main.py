staff = [{"name": "Sam", "contract": "student", "Hours": "20"},
         {"name": "Ram", "contract": "part time", "Hours": "12"},
         {"name": "rishabh", "contract": "student", "Hours": "20"},
         {"name": "michael", "contract": "full time", "Hours": "40"},
         {"name": "james", "contract": "part time", "Hours": "12"},
         {"name": "kelly", "contract": "full time", "Hours": "40"}]


name = input("Name: ")
contract = input("Contract: ")
hours = int(input("Hours: "))

staff.append({"name": name, "contract": contract, "Hours": hours})

for person in staff:
    print(person["name"], person["contract"], person["Hours"])
