# Employee class-ah import panrom
# Import na vera file-la irukkura code-ah namma file-la use pannurathu

from employee import permanentemployee


# Text file-la irukkura employee details-ah read panna function

def load_employees():

    # Employee objects store panna empty list create panrom
    employees = []

    try:

        # "r" mode na file-ah read panna use aagum
        # with statement file-ah automatic-ah close pannidum

        with open("employees.txt", "r") as file:

            # File-la irukkura ovvoru line-ah read panrom
            for line in file:

                # Empty line iruntha skip panrom
                if not line.strip():
                    continue

                # Oru line-ah comma base panni separate panrom
                details = line.strip().split(",")

                # 7 details illaina antha line-ah skip panrom
                if len(details) != 7:
                    continue

                try:

                    # Read panna details use panni object create panrom
                    emp = permanentemployee(
                        int(details[0]),
                        details[1],
                        int(details[2]),
                        details[3],
                        float(details[4]),
                        float(details[5]),
                        float(details[6])
                    )

                    # Create panna object-ah list-la add panrom
                    employees.append(emp)

                # ValueError or IndexError vantha antha record skip aagum
                except (ValueError, IndexError):
                    print("Invalid employee record skipped.")

    # File illaina empty file create panrom
    except FileNotFoundError:

        with open("employees.txt", "w") as file:
            pass

    # Employee objects irukkura list-ah return panrom
    return employees


# Pudhu employee details-ah file-la add panna function

def save_employee(emp):

    # "a" mode na existing data delete aagama
    # pudhu data last-la add aagum

    with open("employees.txt", "a") as file:

        # Employee details-ah comma separated format-la write panrom
        file.write(
            f"{emp.emp_id},{emp.name},{emp.age},{emp.department},"
            f"{emp.basic_salary},{emp.allowance},{emp.deductions}\n"
        )


# Update and Delete operation-ku full employee list-ah save panrom

def save_all_employees(employees):

    # "w" mode na old data overwrite aagum

    with open("employees.txt", "w") as file:

        # Employees list-la irukkura ovvoru object-ah access panrom
        for emp in employees:

            # Ovvoru employee details-ah file-la write panrom
            file.write(
                f"{emp.emp_id},{emp.name},{emp.age},{emp.department},"
                f"{emp.basic_salary},{emp.allowance},{emp.deductions}\n"
            )