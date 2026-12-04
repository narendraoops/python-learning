# # region ***************** Hello World demo **********************
# print("Hello, Python!")
# # endregion


# # region ***************** Variable demo **********************
# # Variables: no type, no 'var', no semicolon
# name = "Narendra"
# years = 16
# rating = 4.5
# is_learning = True

# print(name)
# print(years)

# # f-string: put variables inside text
# print(f"{name} has {years} years of experience")

# # type() shows what type Python decided
# print(type(name))
# print(type(years))
# print(type(rating))
# print(type(is_learning))
# # endregion


# # region ***************** Dynamic typing demo **********************
# # The same variable can hold a different type
# years = "sixteen"
# print(years)
# print(type(years))
# # endregion


# # region ***************** Strong typing demo **********************
# # Python won't mix text and numbers: "Experience: " + age gives TypeError
# age = 16
# print("Experience: " + str(age))   # Fix 1: str()
# print(f"Experience: {age}")        # Fix 2: f-string (best)
# print("Experience:", age)          # Fix 3: comma in print
# # endregion


# # region ***************** input() demo **********************
# # input() waits for the user to type and press Enter
# city = input("Enter your city: ")
# print(f"Welcome from {city}!")
# print(type(city))

# # input() ALWAYS returns a string, even if you type a number
# age = input("Enter your age: ")
# print(type(age))

# # Convert the string to an int before doing maths
# age = int(age)
# print(type(age))
# print(f"Next year you will be {age + 1}")
# # endregion

# region ***************** Exercise: calculator **********************
n1 = input("Enter first number: ")
n2 = input("Enter second number: ")

print(f"sum: {int(n1)+int(n2)}")
print(f"Product: {int(n1)*int(n2)}")

div = int(n1) / int(n2)
print(type(div))
print(f"Division: {div}")
print(f"Division: {div:.2f}")    # 1.67
                                                                                                                                                                                                                                                                                                                                                                                                                           
# # endregion