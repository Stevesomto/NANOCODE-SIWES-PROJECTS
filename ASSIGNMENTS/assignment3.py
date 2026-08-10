employees = [
("John", "Backend", 85000), ("Mary", "Frontend", 92000), ("James", "UI/UX", 75000), ("Emmanuel", "Python", 95000), ("Harry", "Data Anlysis", 72000), ("Bright", "Cyber Security", 75000), ("Felix", "Vibe Coding", 65000), ("Mandy", "Marketing", 70000), ("Julius", "Javascript", 88000)
]

# Above is a list of tuples that contains employees data; name department and salary, use the data
# above to attempt the following tasks
# 1. Delete the last employee whose name appeared last in the database
# 2. Replace the data at index 4 with ("Moses", "Data Science", 102,000)
# 3. Print the salaries of the following employees
# I. Bright
# II. James
# III. Mandy
# IV. Julius
#4. With a list comprehension, print all the names of employees whose salaries a less than 80,000


# 1. Delete the last employee whose name appeared last in the database
employees.pop()
print(employees)

print("---------------------------------------------------------------")
# 2. Replace the data at index 4 with ("Moses", "Data Science", 102,000)
employees[4] = ("Moses", "Data Science", 102,000)
print(employees)


print("---------------------------------------------------------------")
# 3. Print the salaries of the following employees
# I. Bright
# II. James
# III. Mandy
# IV. Julius

for name, department, salary in employees:
    if name in ["Bright", "James", "Mandy", "Julius"]:
        print(f'{name}: {salary}')

print("---------------------------------------------------------------")
#4. With a list comprehension, print all the names of employees whose salaries a less than 80,000

low_salary = [name for name, department, salary in employees if salary < 80000]

print(low_salary)