# # region ***************** List demo **********************

# # Create a list: square brackets, items separated by commas
# skills = ["C#", "SQL", "Azure"]
# print(skills)
# print(len(skills))

# # Index: starts at 0
# print(skills[0])
# print(skills[-1])          # negative index counts from the end

# # Add items
# skills.append("Python")            # add at the end
# skills.insert(1, "Angular")        # add at position 1
# print(skills)

# # Remove items
# skills.remove("SQL")               # remove by value
# last = skills.pop()                # remove the last item and return it
# print(last)
# print(skills)

# # Check if an item exists
# print("Azure" in skills)
# print("Java" in skills)

# # Slicing: [start:stop] - stop is NOT included
# numbers = [10, 20, 30, 40, 50]
# print(numbers[1:3])
# print(numbers[:2])
# print(numbers[2:])

# # Sorting
# numbers.sort(reverse=True)         # sorts the list itself
# print(numbers)

# # endregion


# region ***************** Tuple demo **********************

# # Create a tuple: round brackets
# employee = ("Narendra", "Tech Lead", 16)
# print(employee)
# print(employee[0])
# print(len(employee))

# # Unpacking: put each item into its own variable
# name, role, years = employee
# print(f"{name} is a {role} with {years} years")

# # A single-item tuple needs a trailing comma
# single = ("Python",)
# not_a_tuple = ("Python")
# print(type(single))
# print(type(not_a_tuple))

# # Swap two values in one line (uses tuples behind the scenes)
# a = 1
# b = 2
# a, b = b, a
# print(a, b)
# # endregion


# # region ***************** Dictionary demo **********************

# # Create a dictionary: key: value pairs inside curly brackets
# employee = {
#     "name": "Narendra",
#     "role": "Tech Lead",
#     "years": 16,
# }
# print(employee)
# print(employee["name"])

# # Add a new key, or update an existing one
# employee["city"] = "Pune"       # new key -> added
# employee["years"] = 17          # existing key -> updated
# print(employee)

# # Safe read with get()
# print(employee.get("salary"))
# print(employee.get("salary", "Not set"))

# # Check if a key exists
# print("role" in employee)

# # Remove a key
# del employee["city"]

# # Loop through keys and values
# for key, value in employee.items():
#     print(f"{key}: {value}")

# # Nested data: this is what an AI API response looks like
# response = {
#     "model": "my-chat-model",
#     "choices": [
#         {"message": {"role": "assistant", "content": "Hello!"}}
#     ],
# }
# print(response["choices"][0]["message"]["content"])

# # endregion


# # region ***************** Set demo **********************

# # Create a set: curly brackets, but no key: value pairs
# skills = {"C#", "SQL", "Azure", "SQL"}
# print(sorted(skills))           # the duplicate "SQL" is gone
# print(len(skills))

# skills.add("Python")
# skills.add("C#")                # already there, so nothing happens
# print("Python" in skills)

# # Remove duplicates from a list
# tags = ["ai", "python", "ai", "azure", "python"]
# unique_tags = sorted(set(tags))
# print(unique_tags)

# # Set operations: compare two groups
# my_skills = {"C#", "SQL", "Azure", "Python"}
# job_skills = {"Python", "Azure", "Docker", "Kubernetes"}

# print(sorted(my_skills & job_skills))   # in both
# print(sorted(job_skills - my_skills))   # the job needs, I don't have
# print(sorted(my_skills | job_skills))   # everything combined

# # An empty set needs set(), not {}
# empty = set()
# print(type(empty))
# print(type({}))

# # endregion


# # region ***************** List comprehension demo **********************

# numbers = [1, 2, 3, 4, 5, 6]

# # The normal loop way
# squares = []
# for n in numbers:
#     squares.append(n * n)
# print(squares)

# # List comprehension: the same result in one line
# squares = [n * n for n in numbers]
# print(squares)

# # With a condition (filter)
# evens = [n for n in numbers if n % 2 == 0]
# print(evens)

# # Transform strings
# skills = ["c#", "sql", "azure", "python"]
# upper_skills = [s.upper() for s in skills]
# print(upper_skills)

# # Dictionary comprehension
# skill_lengths = {s: len(s) for s in skills}
# print(skill_lengths)

# # endregion


# region ***************** Exercise **********************

employees = [
    {"name": "Amit", "role": "Developer", "years": 3, "skills": ["C#", "SQL"]},
    {"name": "Priya", "role": "QA", "years": 5, "skills": ["Selenium", "Python"]},
    {"name": "Rahul", "role": "Developer", "years": 8, "skills": ["C#", "Azure", "Python"]},
    {"name": "Sneha", "role": "Tech Lead", "years": 12, "skills": ["C#", "Azure", "SQL"]},
]

# Task 1: print each employee as "Name - Role - X years"
# Note: single quotes inside the f-string, because the f-string uses double quotes
for emp in employees:
    print(f"{emp['name']} - {emp['role']} - {emp['years']} years")

# Task 2: names of employees with 5 or more years (list comprehension)
senior_names = [emp["name"] for emp in employees if emp["years"] >= 5]
print(senior_names)

# Task 2 practice: names of all Developers
developers = [emp["name"] for emp in employees if emp["role"] == "Developer"]
print(developers)

# Task 3: total years of experience
# Way 1: loop
total = 0
for emp in employees:
    total += emp["years"]
print(f"Total experience: {total} years")

# Way 2: sum() with a generator expression (like C# employees.Sum(e => e.Years))
total = sum(emp["years"] for emp in employees)
print(f"Total experience: {total} years")

# Task 4: unique skills across the team (set + two loops)
all_skills = set()
for emp in employees:
    for skill in emp["skills"]:
        all_skills.add(skill)
print(sorted(all_skills))

# Task 5 (bonus): count how many employees have each skill
# Pattern: dict.get(key, 0) + 1
skill_count = {}
for emp in employees:
    for skill in emp["skills"]:
        skill_count[skill] = skill_count.get(skill, 0) + 1
print(skill_count)

# endregion
