import json


# # region ***************** Text file demo **********************

# with open("notes.txt", "w", encoding="utf-8") as file:
#     file.write("Python learning notes\n")
#     file.write("Lesson 2: files and JSON\n")

# # Append to it ("a" = add to the end)
# with open("notes.txt", "a", encoding="utf-8") as file:
#     file.write("This line was appended\n")

# # Read the whole file at once
# with open("notes.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(content)

# # Read it line by line
# with open("notes.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         print(line.strip())

# # endregion


# region ***************** JSON demo **********************

# A Python dictionary (shaped like an API request or response)
employee = {
    "name": "Narendra",
    "role": "Tech Lead",
    "years": 16,
    "skills": ["C#", "Azure", "Python"],
    "is_certified": True,
    "manager": None,
}

# Python -> JSON text
json_text = json.dumps(employee, indent=2)
print(json_text)
print(type(json_text))

# JSON text -> Python
data = json.loads(json_text)
print(data["skills"][0])
print(type(data))

# Save to a JSON file
with open("employee.json", "w", encoding="utf-8") as file:
    json.dump(employee, file, indent=2)

# Load from a JSON file
with open("employee.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded["name"], loaded["years"])

# endregion