import requests
import json

# region ***************** GET request demo **********************

# url = "https://api.github.com/users/narendraoops"
# #url = "https://api.github.com/users/this-user-does-not-exist-xyz123" #wrong url

# response = requests.get(url, timeout=10)

# print(response.status_code)
# print(response.headers["Content-Type"])

# response.raise_for_status()      # stop with an error if the status is 4xx or 5xx

# data = response.json()           # JSON text -> Python dictionary
# print(type(data))
# print(data["login"])
# print(data["public_repos"])
# print(data["html_url"])

# endregion


# region ***************** POST request demo **********************

# url = "https://jsonplaceholder.typicode.com/posts"

# new_post = {
#     "title": "Learning Python",
#     "body": "Day 2: calling REST APIs",
#     "userId": 1,
# }

# headers = {
#     "api-key": "not-a-real-key",     # AI APIs expect your key in a header like this
# }

# try:
#     response = requests.post(url, json=new_post, headers=headers, timeout=10)
#     response.raise_for_status()

#     created = response.json()
#     print(response.status_code)
#     print(created)
#     print(f"New id: {created['id']}")
# except requests.exceptions.RequestException as e:
#     print(f"Request failed: {e}")

# endregion


# region ***************** Exercise **********************

# TASKS
# 1. Write a function get_repos(username) that calls
#    https://api.github.com/users/<username>/repos
#    and returns the list of repositories.
#    Use a timeout and raise_for_status(). If the request fails,
#    print the error and return an empty list.
# 2. Using a list comprehension, keep only these fields from each repo:
#    name, language ("Unknown" if empty), and updated date (YYYY-MM-DD).
# 3. Print each repo as: "name | language | updated YYYY-MM-DD"
# 4. Count how many repos use each language, and print the counts.
# 5. Save the simplified list to repos.json.

# SOLUTION

# Task 1: a function that calls the API safely
def get_repos(username):
    """Return the user's public repositories, or an empty list if the call fails."""
    url = f"https://api.github.com/users/{username}/repos"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()                 # a list of dictionaries
    except requests.exceptions.RequestException as e:
        print(f"Could not fetch repos: {e}")
        return []


repos = get_repos("narendraoops")

# Task 2: keep only the fields we need
summary = [
    {
        "name": repo["name"],
        "language": repo["language"] or "Unknown",   # None -> "Unknown"
        "updated": repo["updated_at"][:10],          # "2026-12-06T16:40:00Z" -> "2026-12-06"
    }
    for repo in repos
]

# Task 3: print each repo
for item in summary:
    print(f"{item['name']} | {item['language']} | updated {item['updated']}")

# Task 4: count repos per language (the dict.get(key, 0) + 1 pattern)
language_count = {}
for item in summary:
    language_count[item["language"]] = language_count.get(item["language"], 0) + 1
print(language_count)

# Task 5: save to a JSON file
with open("repos.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=2)
print(f"Saved {len(summary)} repos to repos.json")

# endregion