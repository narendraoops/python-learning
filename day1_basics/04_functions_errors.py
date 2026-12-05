# # region ***************** Basic function demo **********************

# # Define a function with def
# def greet():
#     print("Hello from a function!")

# greet()        # call it


# # Parameters
# def greet_person(name):
#     print(f"Hello, {name}!")

# greet_person("Narendra")
# greet_person("Priya")


# # Return a value
# def add(a, b):
#     return a + b

# result = add(5, 3)
# print(result)
# print(add(10, 20))


# # A function without return gives back None
# value = greet()
# print(value)


# # Type hints and a docstring
# def multiply(a: int, b: int) -> int:
#     """Return the product of two numbers."""
#     return a * b

# print(multiply(4, 5))



# # endregion


# # region ***************** Default, keyword and multiple return demo **********************
# # Default value: used when the caller doesn't pass that argument
# def say_hello(name, greeting="Hello"):
#     print(f"{greeting}, {name}!")

# say_hello("Narendra")                    # uses the default
# say_hello("Narendra", "Good morning")    # overrides the default


# # Keyword arguments: name the parameter when calling
# def create_profile(name, role, years):
#     print(f"{name} | {role} | {years} years")

# create_profile("Amit", "Developer", 3)                     # by position
# create_profile(years=12, name="Sneha", role="Tech Lead")   # by name, any order


# # Return several values (Python packs them into a tuple)
# def min_max(numbers):
#     return min(numbers), max(numbers)

# result = min_max([4, 9, 1, 7])
# print(result)
# print(type(result))

# lowest, highest = min_max([4, 9, 1, 7])   # unpack into two variables
# print(f"Lowest: {lowest}, Highest: {highest}")
# # endregion


# region ***************** *args, **kwargs and lambda demo **********************

# # *args: accept any number of positional arguments
# def total(*numbers):
#     print(type(numbers))
#     return sum(numbers)

# print(total(1, 2))
# print(total(10, 20, 30, 40))


# # **kwargs: accept any number of keyword arguments
# def show_details(**details):
#     print(type(details))
#     for key, value in details.items():
#         print(f"{key}: {value}")

# show_details(name="Narendra", role="Tech Lead", city="Pune")


# # lambda: a small one-line function without a name
# square = lambda x: x * x
# print(square(5))

# # Most common use: as the key for sorting
# employees = [("Amit", 3), ("Sneha", 12), ("Priya", 5)]
# by_years = sorted(employees, key=lambda emp: emp[1])
# print(by_years)

# # endregion


# # region ***************** try / except demo **********************

# # Basic try / except: catch the error instead of crashing
# try:
#     age = int(input("Enter your age: "))
#     print(f"Next year you will be {age + 1}")
# except ValueError:
#     print("That's not a valid number")


# # Catch different errors separately
# def divide(a, b):
#     try:
#         result = a / b
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#         return None
#     except TypeError:
#         print("Both values must be numbers")
#         return None
#     else:
#         print("Division worked")
#         return result
#     finally:
#         print("divide() finished")

# print(divide(10, 2))
# print(divide(10, 0))
# print(divide(10, "a"))


# # Get the error message with 'as'
# try:
#     number = int("abc")
# except ValueError as e:
#     print(f"Error: {e}")


# # Keep asking until the input is valid (while True from Lesson 2)
# while True:
#     try:
#         years = int(input("Enter years of experience: "))
#         break
#     except ValueError:
#         print("Please enter a whole number")
# print(f"You entered {years}")

# # endregion


# region ***************** raise demo **********************

# raise: throw your own error when a value is invalid
def set_experience(years):
    if years < 0:
        raise ValueError("Experience cannot be negative")
    print(f"Experience set to {years} years")

set_experience(16)

try:
    set_experience(-2)
except ValueError as e:
    print(f"Error: {e}")


# Your own error type (a small preview of classes, coming in Lesson 5)
class InsufficientBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(f"Cannot withdraw {amount}, balance is {balance}")
    return balance - amount

try:
    print(withdraw(1000, 300))
    print(withdraw(1000, 5000))
except InsufficientBalanceError as e:
    print(f"Error: {e}")

# endregion


# region ***************** Exercise **********************

# region ***************** Exercise **********************

# Task 1: keep asking until the user types a valid whole number
def get_number(prompt):
    """Ask until the user enters a valid whole number, then return it."""
    while True:
        try:
            return int(input(prompt))     # return also exits the loop
        except ValueError:
            print("Please enter a whole number")


# Task 2: calculate the bonus from salary and rating (default rating = 3)
def calculate_bonus(salary, rating=3):
    """Return the bonus amount. Raise ValueError if rating is not 1-5."""
    if rating < 1 or rating > 5:          # same as: if not 1 <= rating <= 5:
        raise ValueError("Rating must be between 1 and 5")

    if rating == 5:
        return salary * 0.20
    elif rating == 4:
        return salary * 0.10
    elif rating == 3:
        return salary * 0.05
    else:
        return 0


# Task 3: use both functions
salary = get_number("Enter salary: ")
rating = get_number("Enter rating (1-5): ")

try:
    bonus = calculate_bonus(salary, rating)
    print(f"Bonus: {bonus}")
except ValueError as e:
    print(f"Error: {e}")


# Task 4 (bonus): average of any number of values
def average(*numbers):
    """Return the average. Raise ValueError if no numbers are given."""
    if len(numbers) == 0:
        raise
    
# endregion