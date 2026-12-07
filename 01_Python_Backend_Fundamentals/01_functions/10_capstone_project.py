"""
Employee Payroll Management System
Objective: Build a Python program that manages employee salary calculations using different types of functions.

"""

#Add Employee (keyword arguments:**kwargs)
def add_employee(**kwargs): 
    """Create and return employee information."""
    return kwargs

#Calculate allowances (*args)
def calculate_allowance(*allowance): 
    """Calcualte total employee allowance"""
    return sum(allowance)

# Calculate Bonus (Default Argument)
def calculate_bonus(salary, percentage=10):
    """Calculate employee bonus."""
    return salary * percentage / 100


# Calculate Tax (Default Argument)
def calculate_tax(salary, tax_percentage=5):
    """Calculate tax deduction."""
    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    return salary * tax_percentage / 100


# Calculate Gross Salary
def calculate_gross_salary(salary, allowance, bonus):
    """Calculate salary before tax deduction."""
    return salary + allowance + bonus


# Calculate Net Salary
def calculate_net_salary(salary, bonus, tax, allowance=0):
    """Calculate final salary after tax."""
    return salary + bonus + allowance - tax


# Display Employee Information
def display_employee(employee):
    """Display employee details."""
    print("\n========== EMPLOYEE DETAILS ==========")

    for key, value in employee.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


# Generate Payroll Report
def generate_report(employee, gross_salary, tax, net_salary):
    """Generate complete employee payroll report."""
    print("\n========== PAYROLL REPORT ==========")

    print(f"Employee ID   : {employee['employee_id']}")
    print(f"Employee Name : {employee['name']}")
    print(f"Department    : {employee['department']}")

    print("------------------------------------")
    print(f"Basic Salary  : Rs. {employee['salary']:,.2f}")
    print(f"Allowances    : Rs. {employee['allowance']:,.2f}")
    print(f"Bonus         : Rs. {employee['bonus']:,.2f}")
    print(f"Gross Salary  : Rs. {gross_salary:,.2f}")
    print(f"Tax           : Rs. {tax:,.2f}")
    print("------------------------------------")
    print(f"Net Salary    : Rs. {net_salary:,.2f}")
    print("====================================")


# Lambda Function
# Sort employees by salary
def sort_employees(employees):
    return sorted(
        employees,
        key=lambda employee: employee["salary"],
        reverse=True
    )


# Recursive Function
# Calculate factorial (demonstration of recursion)
def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)


#  Find Highest Salary (Built-in Functions)
def highest_salary(employees):
    if not employees:
        return None

    return max(employee["salary"] for employee in employees)


#  Find Average Salary
def average_salary(employees):
    if not employees:
        return 0

    total_salary = sum(employee["salary"] for employee in employees)
    return total_salary / len(employees)


#  Main Function
def main():

    employees = []

    print("====================================")
    print(" EMPLOYEE PAYROLL MANAGEMENT SYSTEM")
    print("====================================")

    # Employee details
    employee = add_employee(
        employee_id=101,
        name="Milan Rai",
        department="IT",
        salary=50000
    )

    # Salary calculations
    allowance = calculate_allowance(1000, 2000, 2000)
    bonus = calculate_bonus(employee["salary"], percentage=10)
    tax = calculate_tax(employee["salary"], tax_percentage=5)

    gross_salary = calculate_gross_salary(
        employee["salary"],
        allowance,
        bonus
    )

    net_salary = calculate_net_salary(
        employee["salary"],
        bonus,
        tax,
        allowance
    )

    # Add calculated details
    employee["allowance"] = allowance
    employee["bonus"] = bonus

    employees.append(employee)

    # Display employee
    display_employee(employee)

    # Generate report
    generate_report(employee, gross_salary, tax, net_salary)

    # Employee statistics
    print("\n========== EMPLOYEE STATISTICS ==========")
    print(f"Total Employees : {len(employees)}")
    print(f"Highest Salary  : Rs. {highest_salary(employees):,.2f}")
    print(f"Average Salary  : Rs. {average_salary(employees):,.2f}")

    # Sort employees
    print("\nEmployees Sorted by Salary:")
    for emp in sort_employees(employees):
        print(f"{emp['name']} - Rs. {emp['salary']:,.2f}")

    # Recursion demonstration
    print(f"\nFactorial of 5: {factorial(5)}")


# Program entry point
if __name__ == "__main__":
    main()
