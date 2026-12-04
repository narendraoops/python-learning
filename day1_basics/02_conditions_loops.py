# # region ***************** if / elif / else demo **********************
# experience = 2

# if experience >= 10:
#  print("Senior level")
# elif experience >= 5:
#     print("Mid level")
# else:
#     print("Junior level")

# print("This line always runs")
# # endregion


# # region ***************** Comparison and logical operators demo **********************
# a = 10
# b = 20

# # Comparison operators: same as C#
# print(a == b)   # equal to
# print(a != b)   # not equal to
# print(a < b)    # less than
# print(a >= b)   # greater than or equal to

# # Logical operators: words, not symbols
# has_dotnet = True
# knows_python = False

# print(has_dotnet and knows_python)   # C#: &&
# print(has_dotnet or knows_python)    # C#: ||
# print(not knows_python)              # C#: !

# # Using them together in an if
# years = 16
# if years >= 10 and has_dotnet:
#     print("Eligible for Tech Lead role")

# # Chained comparison: a Python-only feature
# salary = 25
# if 20 <= salary <= 30:
#     print("Salary in range")

# # One-line if/else (conditional expression)
# level = "Senior" if years >= 10 else "Junior"
# print(level)
# # endregion


# region ***************** for loop demo **********************

# # range(5) gives 0, 1, 2, 3, 4
# for i in range(5):
#     print(i, end=" ")
# print()

# # range(start, stop): stop is NOT included
# for i in range(1, 6):
#     print(i, end=" ")
# print()

# # range(start, stop, step)
# for i in range(0, 20, 5):
#     print(i, end=" ")
# print()

# # Count down with a negative step
# for i in range(5, 0, -1):
#     print(i, end=" ")
# print()

# # Loop over a string, one character at a time
# for letter in "Python":
#     print(letter, end=" ")
# print()

# # Loop over a list (more on lists in Lesson 3)
# skills = ["C#", "SQL", "Azure", "Python"]
# for skill in skills:
#     print(f"Skill: {skill}")

# # endregion


# region ***************** while loop demo **********************

# # while: repeat as long as the condition is True
# count = 1
# while count <= 5:
#     print(count, end=" ")
#     count += 1          # Python has no ++
# print()

# # break: stop the loop early
# for i in range(1, 11):
#     if i == 4:
#         break
#     print(i, end=" ")
# print()

# # continue: skip the rest of this round, go to the next one
# for i in range(1, 11):
#     if i % 2 == 0:
#         continue
#     print(i, end=" ")
# print()

# # while True + break: keep asking until the input is valid
# while True:
#     answer = input("Type 'yes' to continue: ")
#     if answer == "yes":
#         print("Thank you!")
#         break
#     print("Please type yes")

# # endregion


# region ***************** Exercise **********************

# for i in range(1,21):    
#     if(i%3 == 0 and i%5 == 0):
#         print("FizzBuzz")
#     elif(i%3 == 0):
#         print("Fizz")
#     elif(i%5 == 0):
#         print("Buzz")
#     else:    
#         print(i)

secret = 7

for attempt in range(1, 4):
    guess = int(input(f"Attempt {attempt} - enter your guess: "))
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print("Correct!")
        break
else: #for else
    print(f"Out of attempts. The number was {secret}")

# endregion