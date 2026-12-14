# employee class create panrom
# class na employee detials store panna use agura blue print

class employee:
    
    #constructor
    #pudhu object create aagumbothu automatic ha execute aagum.
    #employee detials ellathayum arguments moolama receive pannuvom.
    
    def __init__(self, emp_id, name, age, department, basic_salary, allowance, deductions):
        
        #self use panni employee detials object la store panrom
        
        self.emp_id = emp_id  #employee id store pannum
        self.name = name      #employee name store pannum
        self.age = age        #employee age store pannum
        self.department = department  #employee department store pannum
        self.basic_salary = basic_salary  #employee basic_salary store pannum
        self.allowance = allowance  # employee allowance store pannum
        self.deductions = deductions #employee deductions store pannum
        
    #instance method:
    #object la iruka employee details display panna use aagum
    
    def display_details(self):
        
        #object la store panniruka detials print pannum
        
        print("Employee ID :", self.emp_id)
        print("Name :", self.name)
        print("Age :", self.age)
        print("Department :", self.department)
        print("Basic Salary :", self.basic_salary)
        print("Allowance :", self.allowance)
        print("Deductions :", self.deductions)
        
        
# Inheritance
# employee class oda properties ha permanent employee class inherit pannum

class permanentemployee(employee):
    
    # polymorphism
    # parent class la irukura same method ha child class override pannuthu
    
    def display_details(self):
        
        # super () use panni parent class method ha call panrom
        super().display_details()
        
        # child class la extra infromation display panrom
        
        print("employee type: permanent")
    
