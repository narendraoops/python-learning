# Day 2 Interview Notes: Python for AI

Short answers to practise out loud. Each answer is written to be said in 20–40 seconds.

**Status:** ✅ Practised hands-on · 🔜 Coming in a later lesson (don't claim it yet)

---

## 1. How to describe my experience

> "I'm a .NET technical lead with 16 years of experience, mostly C#, SQL Server and Azure. I'm Azure AI-200 certified, and I'm building hands-on Python skills for AI work: project setup with virtual environments, managing packages, keeping secrets out of code, and calling Azure OpenAI from Python. My practice code is on GitHub. My Python is at beginner level, but the concepts map closely to what I know from .NET, so I pick it up quickly."

**Tips**
- Say "beginner level" for Python. It's honest, and the GitHub repo backs it up.
- Lead with strengths: Azure, enterprise delivery, and the AI-200 certification.
- Compare with .NET when it helps: it shows you understand the concept, not just the syntax.

---

## 2. Python project setup ✅ (Lesson 1)

**What is a virtual environment, and why use one?**
An isolated folder with a project's own Python and packages. It prevents version conflicts between projects and keeps the global Python clean. Created with `python -m venv .venv`, activated with `.venv\Scripts\Activate.ps1` on Windows.

**How do you manage dependencies in Python?**
A virtual environment per project, `pip` to install packages, and `requirements.txt` to record exact versions. Anyone can recreate the setup with `pip install -r requirements.txt`. In .NET terms, pip is NuGet, PyPI is nuget.org, and `requirements.txt` is the `PackageReference` list.

**What does `pip freeze` do?**
Lists every installed package with its exact version (`openai==3.65.0`). Saved to `requirements.txt`, it makes the setup repeatable, similar to a lock file.

**Why isn't `.venv` committed to Git?**
It's large, machine-specific, and can be rebuilt from `requirements.txt`. Only the package list is committed.

**How do you keep API keys out of code?**
Locally, in a `.env` file that's listed in `.gitignore`, read at runtime with `python-dotenv` and `os.getenv()`. I also commit a `.env.example` with placeholder values, so others know which settings are needed. In production, I'd use Azure Key Vault or a managed identity instead of keys in files.

**`import os` vs `from dotenv import load_dotenv`?**
`import os` brings in the whole module, used as `os.getenv(...)`. `from ... import ...` brings in one name, used directly as `load_dotenv()`. Similar to `using` in C#.

**`is` vs `==`?**
`==` compares values. `is` checks whether two variables point to the same object. For `None`, the convention is `is None` / `is not None`.

**Why use `python -m pip` instead of `pip`?**
It guarantees pip runs with the Python you expect (the active venv), and on Windows it's the safe way to upgrade pip itself.

---

## 3. Core AI concepts

**AI vs ML vs Generative AI?**
AI is the broad field of machines doing tasks that need intelligence. ML is a part of AI where systems learn patterns from data. Generative AI is ML that creates new content (text, images, code) rather than just classifying or predicting.

**What is an LLM?**
A Large Language Model: trained on huge amounts of text to predict the next token. That one skill lets it answer questions, summarise, translate and write code. GPT models are LLMs.

**What is a token?**
The unit an LLM reads and writes: a word or part of a word. Roughly, 1 token is about ¾ of an English word. Pricing, quotas and context limits are all counted in tokens.

**What is a prompt, and what is prompt engineering?**
The prompt is the input sent to the model. Prompt engineering means writing it well: clear instructions, relevant context, examples, and the output format you want.

**What is the context window?**
The maximum number of tokens the model can handle in one request, including both the prompt and the answer. Anything beyond it is cut off or rejected.

**What is temperature?**
A setting for randomness. Low (near 0) gives consistent, focused answers, good for facts and code. Higher gives more varied, creative answers.

**What is a hallucination?**
When the model states something false with confidence. It generates likely-sounding text and doesn't verify facts. Reduced with RAG, clear instructions, and asking it to say when it doesn't know.

**What is RAG?**
Retrieval-Augmented Generation: first retrieve relevant documents (usually by embedding search), add them to the prompt, then let the LLM answer from them. It lets the model use your own, current data without retraining, and reduces hallucinations.

---

## 4. Calling an LLM 🔜 (Lesson 3)

**What did you build?**
A Python app that calls an Azure OpenAI deployment (`gpt-5.4-nano`) with the `openai` SDK's `AzureOpenAI` client, reading the endpoint, key, deployment name and API version from a `.env` file. It includes a terminal chatbot that keeps the conversation history.

**What do you need before calling Azure OpenAI?**
A subscription, a resource group, an Azure OpenAI resource, and a model deployment. In code: the endpoint, a key (or Entra ID token), the deployment name, and the API version.

**What's the difference between an ARM deployment and a model deployment?**
An ARM deployment is the record of creating Azure resources. A model deployment is a configured model inside an Azure OpenAI resource; code calls it by name.

**What are the system, user and assistant roles?**
System sets behaviour, rules and format. User is the person's input. Assistant is the model's earlier replies.

**Does the model remember the conversation?**
No, the API is stateless. The app keeps a history list and sends it with every request. Input tokens therefore grow each turn: in my chatbot, three short messages went from 81 to 244 tokens per turn.

**How do you handle long conversations?**
Keep the last N messages, summarise older ones, or use RAG. In a multi-user app, store history per session in a database or cache.

**What's in the response?**
`choices[0].message.content` (the answer), `finish_reason` (`stop`, `length` or `content_filter`) and `usage` (prompt and completion tokens, which is what you're billed for).

**What is `max_completion_tokens`, and the risk with reasoning models?**
A cap on output tokens. With reasoning models, hidden reasoning tokens count towards it, so a low cap can produce an empty or cut-off answer.

**Does every model support temperature?**
No, support varies by model. My `gpt-5.4-nano` deployment accepted it, but some reasoning models only allow the default. Handle `BadRequestError` (HTTP 400) in code.

**What do TPM and RPM mean on a deployment?**
Tokens and requests per minute, the deployment's rate limits. My deployment had 11K TPM and 11 RPM. Going over either returns HTTP 429.

**Why does Azure give two keys?**
To rotate keys without downtime: switch to Key 2, regenerate Key 1.

**How would you secure access in production?**
No keys: a managed identity with the Cognitive Services OpenAI User role. If keys can't be avoided, store them in Key Vault and read them through a managed identity.

**How did you control costs?**
The smallest suitable model, a low TPM limit, a budget with alerts at 50%, 80% and 100%, and a dedicated resource group to delete at the end.

**What are the system, user and assistant roles?**
Each message in a chat request has a role. **System** sets the model's behaviour and rules ("You are a helpful banking assistant"). **User** is the person's input. **Assistant** is the model's earlier replies.

**Does the model remember the conversation?**
No. The API is stateless. To continue a conversation, you send the earlier messages again with each request. That's why long chats cost more tokens.

**How are you charged?**
Per token, with input and output tokens priced separately. Output tokens usually cost more. Smaller models (mini, nano) are cheaper.

**What is streaming?**
Receiving the answer piece by piece as it's generated, instead of waiting for the whole reply. It makes chat interfaces feel faster.

---

## 5. Embeddings and search 🔜 (Lesson 4)

**What is an embedding?**
A list of numbers (a vector) that represents the meaning of a text. Texts with similar meaning have vectors that are close together.

**What is a vector database?**
A database built to store embeddings and quickly find the ones closest to a query vector. Examples include Azure AI Search, and PostgreSQL with the pgvector extension.

**What is cosine similarity?**
A way to measure how similar two vectors are by the angle between them. Close to 1 means very similar meaning; close to 0 means unrelated.

**Semantic search vs keyword search?**
Keyword search matches exact words. Semantic search matches meaning, so "salary" can find "compensation". Embeddings make semantic search possible.

**What is chunking?**
Splitting long documents into smaller pieces before creating embeddings, so each piece fits the model's limits and search results are more precise.

---

## 6. Azure OpenAI specifics (partly ✅ from setup)

**Resource vs deployment vs model?**
The **resource** is the Azure OpenAI service instance, with its own endpoint and keys. A **deployment** is a named instance of a specific **model** inside that resource. In code, you call the **deployment name**, not the model name.

**What do you need to call Azure OpenAI from code?**
The endpoint URL, a key (or Entra ID authentication), and the deployment name.

**What is quota (TPM / RPM)?** ✅
Tokens Per Minute and Requests Per Minute. Quota is set per subscription, per region, per model. It's a rate limit, not free usage: you still pay per token. I checked my own quotas with `az cognitiveservices usage list`.

**What deployment types are there?**
Standard (pay per token, in one region), Global Standard (pay per token, Azure routes the request to available capacity worldwide), Data Zone (keeps processing within a geography such as the US or EU), and Provisioned (reserved capacity, paid for in advance, for steady high volume).

**API key vs Entra ID authentication?**
Keys are simple but must be stored and rotated carefully. Entra ID with a managed identity avoids keys entirely: the app proves who it is through Azure, and access is controlled with role assignments. Preferred for production.

**How do you control cost?** ✅
Use small models where they're good enough, set budget alerts in Cost Management, and delete unused resources. Note: a budget only sends alerts; it doesn't stop spending.

**Does Azure OpenAI filter content?**
Yes. It includes content filters that check prompts and responses for harmful content categories. They can be configured per deployment.

---

## 7. Bigger-picture questions

**Prompt engineering vs RAG vs fine-tuning: when to use which?**
Start with prompt engineering: cheapest and fastest. Use RAG when the model needs your own or up-to-date data. Use fine-tuning when you need a consistent style or format, or a specialised behaviour that prompts can't achieve. It costs more and needs training data.

**What is function (tool) calling?**
The model can ask your code to run a function you've described, such as looking up an order, and then use the result in its answer. It's how LLMs connect to real systems.

**What is an AI agent?**
An LLM that can plan steps and call tools in a loop to complete a task, rather than giving a single answer.

**What is MCP?**
Model Context Protocol: an open standard for connecting AI applications to tools and data sources through a common interface, so one tool server can work with many AI apps.

**What are Microsoft's Responsible AI principles?**
Fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability.

---

## 8. One-line revision

| Term | One line |
|---|---|
| venv | Isolated per-project Python and packages |
| pip / PyPI | Package manager / package source (NuGet / nuget.org) |
| requirements.txt | Exact package list; `pip install -r` recreates it |
| .env | Local secrets file, never committed |
| LLM | Model that predicts the next token |
| Token | About ¾ of a word; the unit for cost and limits |
| Context window | Max tokens per request (prompt + answer) |
| Temperature | Randomness: low = focused, high = creative |
| Hallucination | Confident but false output |
| System message | Sets the model's behaviour and rules |
| Embedding | Vector representing a text's meaning |
| Cosine similarity | How close two vectors are in meaning |
| RAG | Retrieve your data, then generate the answer |
| Deployment | Named model instance in an Azure OpenAI resource |
| TPM | Tokens-per-minute quota (a rate limit) |
| Managed identity | Keyless authentication between Azure services |


## 2b. Files, JSON and REST APIs ✅ (Lesson 2)

**How do you call a REST API in Python?**
With the `requests` package: `requests.get(url, timeout=10)` or `requests.post(url, json=data, headers=headers, timeout=10)`. Then `response.raise_for_status()` to fail on 4xx/5xx errors, and `response.json()` to turn the body into a dictionary. I always set a timeout and catch `requests.exceptions.RequestException`.

**How do you work with JSON in Python?**
The built-in `json` module: `json.dumps` / `json.loads` for strings, `json.dump` / `json.load` for files. JSON objects become dictionaries, arrays become lists, `true`/`false` become `True`/`False`, and `null` becomes `None`.

**Why use `with open(...)` for files?**
It closes the file automatically, even if an error happens, like `using` in C#.

**What do 401 and 429 mean when calling an AI API?**
401: the API key is missing or wrong. 429: the rate limit (TPM / RPM quota) was hit, so wait and retry with backoff.

**Why use an SDK instead of raw HTTP calls?**
The SDK handles headers, authentication, JSON building, response parsing and retries. Raw HTTP is useful for understanding what happens underneath, or when no SDK exists.