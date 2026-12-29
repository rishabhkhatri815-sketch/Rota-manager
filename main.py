staff = [{"name": "Sam", "contract": "student", "Hours": "20"},
         {"name": "Ram", "contract": "part time", "Hours": "12"},
         {"name": "rishabh", "contract": "student", "Hours": "20"},
         {"name": "michael", "contract": "full time", "Hours": "40"},
         {"name": "james", "contract": "part time", "Hours": "12"},
         {"name": "kelly", "contract": "full time", "Hours": "40"}]


def main():
    while True:
        print("1. Add staff")
        print("2. Remove staff")
        print("3. View staff")
        print("4. View rota")
        print("5. Quit")
        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            contract = input("Contract: ")
            hours = int(input("Hours: "))
            staff.append({"name": name, "contract": contract, "Hours": hours})

        elif choice == "2":
            name = input("Name to remove: ")
            for person in staff:
                if person["name"] == name:
                    staff.remove(person)
                    print(name, "removed")
                    break

        elif choice == "3":
            for person in staff:
                print(person["name"], person["contract"], person["Hours"])

        elif choice == "4":
            print("Rota coming soon")

        elif choice == "5":
            print("Bye!")
            break


main()
