# employee net salary calculate panna function create panrom

# function create panrom
# basic salary, allowance, deductions arguments ah receive pannum

def calculate_net_salary(basic_salary, allowance, deductions):
    
    # assert use panni salary values negative ha irukka nu check panrom
    
    assert basic_salary >= 0, "Basic Salary cannot be negative"
    assert allowance >= 0, "Allowance cannot be negative"
    assert deductions >= 0, "Deductions cannot be negative"
    
    #lambda function
    #oru simple calculation ku short function create panrom
    
    calculate = lambda basic, allow, deduct : basic + allow - deduct
    
    # lambda function ku values pass panni result return panrom
    
    return calculate(basic_salary, allowance, deductions)

# ella employee oda salary calculate panna function

def calculate_all_salaries(employees):
    
    # map() use panni ovvoru employee oda salary calculate panrom
    # lambda ovvoru employee object ha receive pannum
    
    salaries = list(map(
        lambda emp: calculate_net_salary(
           emp.basic_salary,
           emp.allowance,
           emp.deductions 
        ),
        employees
    ))
    
    #calculate panna salaries list ha return panrom
    
    return salaries