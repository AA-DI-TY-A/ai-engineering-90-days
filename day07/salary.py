#Salary to Hourly Explainer

name = input("Your name:")

salary_text = input("Your salary (in AUD): ") 
salary = float(salary_text)

#Total Working Weeks in a Year
weeks = 52

#Total Hours Worked in a Week
hours = 38

hourly = salary / (weeks * hours)

print(f"{name}, this is your hourly rate: ${hourly:.2f} per hour")
