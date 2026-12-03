# name = "shashank"
# age = 23
# salary = 100000000.00
# employment_status = True

# print(type(name))
# print(type(age))
# print(type(salary))
# print(type(employment_status))

# # *************************************************************************** #

# revenue_per_second = "2500"
# revenue_per_second_in_int = int(revenue_per_second)
# print(revenue_per_second_in_int + 500)

# # *************************************************************************** #

# programming_languages_list = ["Python", "Java", "C++"]
# print(programming_languages_list)

# programming_languages_list_new = ["Golang", "Rust"]
# print(programming_languages_list_new)

# programming_languages_list.extend(programming_languages_list_new)
# print(programming_languages_list)

# programming_languages_list.remove("Java")
# print(programming_languages_list)

# # *************************************************************************** #

# a = [1, 2, 3, 4, 5]
# b = a
# print(a == b)
# print(a is b)

# b.append(6)
# print(b)
# print(a)

# # *************************************************************************** #

# no_value_variable = None
# print(type(no_value_variable))

# # *************************************************************************** #

print("Welcome to the program!", end='\n\n')

name: str = input("Enter your name please: ")
age: int = int(input("Enter your age please: "))
email: str = input("Enter your email please: ")
try:
    account_balance = int(input("Enter account balance: "))
except ValueError:
    print("Invalid account balance.")
    account_balance = 0

course_list: list = input("Enter courses separated by a space: ").split() 

new_courses: list = input("Enter 2 new courses separated by a space: ").split()

course_list.extend(new_courses)

if "java" in course_list:
    course_list.remove("java")

course_list_copy: list = course_list.copy()

course_list_copy.append("css")

if(account_balance > 0):
    print("You are set!")
else:
    print("Insufficient balance.")

print("\n------------ USER PROFILE ------------\n")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Email Address: {email}")
print(f"Account Balance: {account_balance}")
print(f"Courses: {course_list}")
print(f"Additional Courses: {new_courses}")
print(f"Courses Copy: {course_list_copy}")

