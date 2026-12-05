# Python Learning Plan

**Goal:** learn Python to a beginner level, from basics to calling AI models, building on a .NET (C#) background.

**Tools:** Python 3.10, VS Code with the Python extension, Git, GitHub (`narendraoops/python-learning`)

**Status:** ✅ Done · ⬜ To do

---

## Setup ✅

- [x] Check Python, pip and the VS Code Python extension
- [x] Git: `init`, `.gitignore`, first commit
- [x] GitHub: `gh auth login`, create the repo, first push

---

## Day 1: Core Python (`day1_basics/`)

| # | Lesson | Topics | File | Status |
|---|---|---|---|---|
| 1 | Hello World and variables | `print`, comments, variables, `str` / `int` / `float` / `bool`, `type()`, dynamic vs strong typing, f-strings, `input()`, `int()`, `/` vs `//`, `TypeError`, `ValueError` | `01_hello.py` | ✅ |
| 2 | Conditions and loops | `if` / `elif` / `else`, indentation, comparison and logical operators (`and`, `or`, `not`), chained comparison, conditional expression, `for` + `range()`, `while`, `break`, `continue`, `for ... else` | `02_conditions_loops.py` | ✅ |
| 3 | Collections | list, tuple, dict, set, slicing, `sorted()` vs `.sort()`, list and dict comprehension | `03_collections.py` | ✅ |
| 4 | Functions and errors | `def`, `return`, default and keyword arguments, returning several values, `*args`, `**kwargs`, `lambda`, `try` / `except` / `else` / `finally`, `raise`, custom error classes | `04_functions_errors.py` | ✅ |
| 5 | Classes | `class`, `__init__`, `self`, methods, inheritance | `05_classes.py` | ⬜ |

---

## Day 2: Python for AI (`day2_ai/`)

| # | Lesson | Topics | File | Status |
|---|---|---|---|---|
| 1 | Project setup | Virtual environment (`venv`), `pip`, `requirements.txt`, `.env` for API keys | — | ⬜ |
| 2 | Files, JSON and REST APIs | Reading and writing files, `json` module, `requests` library | `01_files_json.py`, `02_api_call.py` | ⬜ |
| 3 | Calling an LLM | Prompt, system message, response; Ollama (local) and/or Azure OpenAI | `03_chatbot.py` | ⬜ |
| 4 | Embeddings | Turning text into vectors, comparing them, finding the closest answer | `04_embeddings.py` | ⬜ |
| 5 | Interview practice | Answering common Python questions out loud | `interview_qa.md` | ⬜ |

**To decide before Day 2:** which LLM to use: Ollama (free, local), Azure OpenAI (matches AI-200), or Gemini (free tier).

---

## Git workflow for each lesson

```powershell
git switch -c day1-lessonN                  # create a branch
# write code and test it
git status                                  # check what changed
git add .                                   # stage the changes
git commit -m "Day 1: Added Lesson N - ..." # commit (past tense)
git switch main                             # go back to main
git merge day1-lessonN                      # bring the lesson into main
git push                                    # send to GitHub
git branch -d day1-lessonN                  # delete the finished branch
```

---

## Interview questions to prepare

- [ ] List vs tuple; mutable vs immutable
- [ ] `TypeError` vs `ValueError`
- [ ] Is Python statically or dynamically typed? (dynamically and strongly typed)
- [ ] `sorted()` vs `.sort()`
- [ ] What is a list comprehension?
- [ ] What are `*args` and `**kwargs`?
- [ ] The mutable default argument problem
- [ ] Does Python have a ternary operator or a `do ... while` loop?
- [ ] What are `self` and `__init__`?
- [ ] `==` vs `is`
- [ ] What is a virtual environment, and why use one?
- [ ] What is a decorator? (the idea only)
- [ ] How do you call a REST API, or an LLM, from Python?