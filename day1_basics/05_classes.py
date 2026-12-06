# # region ***************** Basic class demo **********************

# class Employee:
#     """A simple employee with a name, role and years of experience."""
#     def __init__(self, name, role, years):
#         self.name = name
#         self.role = role
#         self.years = years

#     def introduce(self) :
#         print(f"Hi, I'm {self.name}, a {self.role} with {self.years} years of experience.")

#     def is_senior(self):
#         return self.years >= 10

#     def add_year(self):
#         self.years += 1

# # Create objects: no 'new' keyword
# emp1 = Employee("Narendra", "Tech Lead", 16)
# emp2 = Employee("Amit", "Developer", 3)

# emp1.introduce()
# emp2.introduce()

# print(emp1.is_senior())
# print(emp2.is_senior())

# # Read and change attributes
# print(emp2.years)
# emp2.add_year()
# print(emp2.years)

# print(type(emp1))
 

# # endregion


# # region ***************** __str__ and class attribute demo **********************


# class BankAccount:
#     """A simple bank account."""

#     bank_name = "Python Bank"     # class attribute: shared by all accounts
#     account_count = 0             # counts how many accounts were created

#     def __init__(self, owner, balance):
#         self.owner = owner        # instance attribute: different for each account
#         self.balance = balance
#         BankAccount.account_count += 1

#     def deposit(self, amount):
#         self.balance += amount

#     def __str__(self):
#         return f"{self.owner} | Balance: {self.balance} | {BankAccount.bank_name}"


# acc1 = BankAccount("Narendra", 5000)
# acc2 = BankAccount("Priya", 12000)

# print(acc1)
# print(acc2)

# acc1.deposit(2500)
# print(acc1)

# print(BankAccount.account_count)

# # Changing a class attribute affects every object
# BankAccount.bank_name = "New Python Bank"
# print(acc2)        

# # endregion


# # region ***************** Inheritance demo **********************

# class Person:
#     """Base class."""

#     def __init__(self, name):
#         self.name = name

#     def describe(self):
#         return f"{self.name} is a person"


# class Developer(Person):
#     """Developer inherits from Person."""

#     def __init__(self, name, language):
#         super().__init__(name)          # call the parent constructor
#         self.language = language

#     def describe(self):                 # override the parent method
#         return f"{self.name} writes {self.language}"


# class Manager(Person):
#     """Manager inherits from Person."""

#     def __init__(self, name, team_size):
#         super().__init__(name)
#         self.team_size = team_size

#     def describe(self):
#         base = super().describe()       # reuse the parent's version
#         return f"{base} and manages {self.team_size} people"


# people = [Person("Ravi"), Developer("Amit", "C#"), Manager("Sneha", 7)]

# for p in people:
#     print(p.describe())

# print(isinstance(people[1], Developer))
# print(isinstance(people[1], Person))
# print(isinstance(people[0], Developer))

# # endregion


# region ***************** Encapsulation and @property demo **********************

# endregion

class Account:
    """An account that protects its balance."""

    def __init__(self, owner, balance):
        self.owner = owner            # public
        self._balance = balance       # "private" by convention (one underscore)

    @property
    def balance(self):                # getter: read it like an attribute
        return self._balance

    @balance.setter
    def balance(self, value):         # setter: runs when you assign to it
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount


acc = Account("Narendra", 5000)

print(acc.balance)          # calls the getter (no brackets)
acc.deposit(1000)
print(acc.balance)

acc.balance = 8000          # calls the setter
print(acc.balance)

try:
    acc.balance = -100      # the setter rejects it
except ValueError as e:
    print(f"Error: {e}")

# The underscore is only a convention: Python doesn't block access
print(acc._balance)

# region ***************** Exercise **********************
# TASKS
# 1. Create a base class Staff with:
#    - a class attribute: company = "Python Tech"
#    - __init__(name, salary)
#    - a salary @property with a setter that raises ValueError if salary < 0
#    - a method monthly_pay() that returns salary / 12
#    - __str__ that returns "Name (company) - monthly pay: X"
# 2. Create FullTimeStaff(Staff) that adds a monthly bonus.
#    monthly_pay() = the parent's monthly pay + bonus
# 3. Create Contractor(Staff) with hourly_rate and hours (salary is 0).
#    monthly_pay() = hourly_rate * hours
# 4. Put one of each in a list. Loop through it, print each person,
#    and print the total monthly payroll.
# 5. Try to set a negative salary, and catch the error.

# SOLUTION

# Task 1: base class
class Staff:
    company = "Python Tech"                 # class attribute, shared by all

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary                # goes through the setter, so it's validated

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self._salary = value

    def monthly_pay(self):
        return self.salary / 12

    def __str__(self):
        return f"{self.name} ({Staff.company}) - monthly pay: {self.monthly_pay():.2f}"


# Task 2: child class that adds a bonus
class FullTimeStaff(Staff):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)      # parent sets name and salary
        self.bonus = bonus

    def monthly_pay(self):
        return super().monthly_pay() + self.bonus   # reuse the parent, then add


# Task 3: child class with a completely different calculation
class Contractor(Staff):
    def __init__(self, name, hourly_rate, hours):
        super().__init__(name, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def monthly_pay(self):                  # override
        return self.hourly_rate * self.hours


# Task 4: polymorphism - one loop, three classes
staff_list = [
    Staff("Ravi", 600000),
    FullTimeStaff("Sneha", 1200000, 5000),
    Contractor("Amit", 800, 120),
]

total = 0
for person in staff_list:
    print(person)                           # uses __str__
    total += person.monthly_pay()           # each class uses its own version
print(f"Total monthly payroll: {total:.2f}")


# Task 5: the setter blocks a negative salary
try:
    staff_list[0].salary = -1000
except ValueError as e:
    print(f"Error: {e}")
# endregion