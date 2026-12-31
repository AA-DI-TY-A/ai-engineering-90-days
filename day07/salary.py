#Salary to Hourly Explainer

name = input("Your name:")

salary_text = input("Your salary (in AUD): ") 

try:
    salary = float(salary_text)
except ValueError:
    print("Invalid salary input. Please enter a numeric value.")
    raise SystemExit

is_valid = salary > 0
if not is_valid:
    print("Salary must be greater than 0.")
    raise SystemExit
    
#Total Working Weeks in a Year
weeks = 52

#Total Hours Worked in a Week
hours = 38

hourly = salary / (weeks * hours)

print(f"{name}, this is your hourly rate: ${hourly:.2f} per hour")
