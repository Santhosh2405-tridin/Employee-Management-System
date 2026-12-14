# operations.py file-la irukkura functions-ah import panrom

from operations import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee,
    calculate_employee_salary
)


# Main function create panrom
# Program execution inga irunthu start aagum

def main():

    # Menu options-ah list-la store panrom

    menu = [
        "Add Employee",
        "View Employees",
        "Search Employee",
        "Update Employee",
        "Delete Employee",
        "Calculate Salary",
        "Exit"
    ]

    # while True na condition eppavum True
    # User Exit select pannura varaikkum menu repeat aagum

    while True:

        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")

        # range() use panni menu options display panrom
        for i in range(len(menu)):

            # i + 1 use panni menu number 1-la start aagum
            print(i + 1, ".", menu[i])

        try:

            # User kitta menu choice vaangurrom
            choice = int(input("\nEnter Your Choice: "))

        # Number badhila text kudutha ValueError varum
        except ValueError:

            print("Please Enter a Valid Number")

            # Current loop-ah skip panni menu-ku thirumba pogum
            continue

        # User choice base panni operation execute aagum

        if choice == 1:

            add_employee()

        elif choice == 2:

            view_employees()

        elif choice == 3:

            search_employee()

        elif choice == 4:

            update_employee()

        elif choice == 5:

            delete_employee()

        elif choice == 6:

            calculate_employee_salary()

        elif choice == 7:

            print("Thank You!")

            # while loop-ah stop panrom
            break

        else:

            print("Invalid Choice. Please Try Again")


# Intha file direct-ah run pannumbothu mattum main() execute aagum

if __name__ == "__main__":

    main()