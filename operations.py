# Employee class-ah import panrom
from employee import permanentemployee

# File handling functions-ah import panrom
from file_handler import load_employees, save_employee, save_all_employees

# Salary functions-ah import panrom
from salary import calculate_net_salary, calculate_all_salaries

# Custom exceptions-ah import panrom
from exceptions import DuplicateEmployeeError, EmployeeNotFoundError


# Employee ID use panni employee-ah find panna function

def find_employee_by_id(employees, emp_id):

    # Employees list-la ovvoru employee-ah check panrom
    for emp in employees:

        # ID match aagalaina current loop skip aagum
        if emp.emp_id != emp_id:
            continue

        # ID match aana employee object return aagum
        return emp

    # Employee kidaikkalaina custom error raise panrom
    raise EmployeeNotFoundError("Employee not found")


# Employee details input vaanga function

def get_employee_details(emp_id):

    # User kitta employee details vaangurrom
    name = input("Enter Employee Name: ")

    # Empty name iruntha error raise panrom
    if not name.strip():
        raise ValueError("Employee name cannot be empty")

    age = int(input("Enter Employee Age: "))

    # Age zero or negative-ah irukka koodathu
    if age <= 0:
        raise ValueError("Age must be greater than zero")

    department = input("Enter Department: ")

    if not department.strip():
        raise ValueError("Department cannot be empty")

    # Salary details vaangurrom
    basic_salary = float(input("Enter Basic Salary: "))
    allowance = float(input("Enter Allowance: "))
    deductions = float(input("Enter Deductions: "))

    # Salary values valid-ah irukka nu check panrom
    calculate_net_salary(basic_salary, allowance, deductions)

    # Employee object create panni return panrom
    return permanentemployee(
        emp_id, name, age, department,
        basic_salary, allowance, deductions
    )


# 1. Add Employee operation

def add_employee():

    try:

        # Existing employees-ah file-la irunthu load panrom
        employees = load_employees()

        # Pudhu employee ID vaangurrom
        emp_id = int(input("Enter New Employee ID: "))

        # Duplicate ID irukka nu check panrom
        for emp in employees:

            if emp.emp_id == emp_id:
                raise DuplicateEmployeeError("Employee ID already exists")

        # Employee details vaangurrom
        emp = get_employee_details(emp_id)

        # Pudhu employee-ah text file-la append panrom
        save_employee(emp)

        print("Employee Added Successfully!")

    # Custom exception handle panrom
    except DuplicateEmployeeError as error:
        print(error)

    # Multiple exceptions handle panrom
    except (ValueError, AssertionError) as error:
        print("Invalid Input:", error)


# 2. View All Employees operation

def view_employees():

    # File-la irukkura employees-ah load panrom
    employees = load_employees()

    # Employee list empty-ah irukka nu check panrom
    if not employees:
        print("No Employee Records Found")
        return

    # map() use panni ella employees-oda salary calculate panrom
    salaries = calculate_all_salaries(employees)

    print("\n===== EMPLOYEE DETAILS =====")

    # range() use panni employee list-ah access panrom
    for i in range(len(employees)):

        print("\n----------------------")

        # Employee details display panrom
        employees[i].display_details()

        # Corresponding employee salary display panrom
        print("Net Salary:", salaries[i])

    print("\nAll Employee Records Displayed")


# 3. Search Employee operation

def search_employee():

    try:

        # User kitta employee ID vaangurrom
        emp_id = int(input("Enter Employee ID to Search: "))

        # File-la irukkura employee list load panrom
        employees = load_employees()

        # ID use panni employee-ah find panrom
        emp = find_employee_by_id(employees, emp_id)

        # Employee details display panrom
        emp.display_details()

        # Net salary calculate panrom
        net_salary = calculate_net_salary(
            emp.basic_salary,
            emp.allowance,
            emp.deductions
        )

        print("Net Salary:", net_salary)

    except ValueError as error:
        print("Invalid Input:", error)

    except EmployeeNotFoundError as error:
        print(error)


# 4. Update Employee operation

def update_employee():

    try:

        # Existing employee list load panrom
        employees = load_employees()

        # Update panna employee ID vaangurrom
        emp_id = int(input("Enter Employee ID to Update: "))

        # Employee ID use panni employee-ah find panrom
        emp = find_employee_by_id(employees, emp_id)

        # Pudhu details vaangurrom
        updated_emp = get_employee_details(emp_id)

        # Existing object irukkura position-ah find panrom
        index = employees.index(emp)

        # Old object-ku badhila new object replace panrom
        employees[index] = updated_emp

        # Updated employee list-ah file-la save panrom
        save_all_employees(employees)

        print("Employee Updated Successfully!")

    except ValueError as error:
        print("Invalid Input:", error)

    except AssertionError as error:
        print("Invalid Salary:", error)

    except EmployeeNotFoundError as error:
        print(error)


# 5. Delete Employee operation

def delete_employee():

    try:

        # Employee records load panrom
        employees = load_employees()

        # Delete panna employee ID vaangurrom
        emp_id = int(input("Enter Employee ID to Delete: "))

        # Employee-ah find panrom
        emp = find_employee_by_id(employees, emp_id)

        # Employee object-ah list-la irunthu remove panrom
        employees.remove(emp)

        # Remaining employees-ah file-la save panrom
        save_all_employees(employees)

        print("Employee Deleted Successfully!")

    except ValueError as error:
        print("Invalid Input:", error)

    except EmployeeNotFoundError as error:
        print(error)


# 6. Calculate Employee Salary operation

def calculate_employee_salary():

    try:

        # Employee ID vaangurrom
        emp_id = int(input("Enter Employee ID: "))

        # Employee list load panrom
        employees = load_employees()

        # Employee-ah find panrom
        emp = find_employee_by_id(employees, emp_id)

        # Net salary calculate panrom
        net_salary = calculate_net_salary(
            emp.basic_salary,
            emp.allowance,
            emp.deductions
        )

        print("Employee Name:", emp.name)
        print("Net Salary:", net_salary)

    except ValueError as error:
        print("Invalid Input:", error)

    except AssertionError as error:
        print("Invalid Salary:", error)

    except EmployeeNotFoundError as error:
        print(error)