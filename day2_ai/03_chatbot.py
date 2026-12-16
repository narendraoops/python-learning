import os
from dotenv import load_dotenv
from openai import APIError, AzureOpenAI, BadRequestError

load_dotenv()

client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")

# region ***************** First prompt demo **********************

response = client.chat.completions.create(
    model=deployment,
    messages=[
        {"role": "user", "content": "Explain what an API is in two sentences."},
    ],
)

print(response.choices[0].message.content)
print("---")
print(f"Model:         {response.model}")
print(f"Prompt tokens: {response.usage.prompt_tokens}")
print(f"Answer tokens: {response.usage.completion_tokens}")
print(f"Total tokens:  {response.usage.total_tokens}")

# endregion


# region ***************** System message and settings demo **********************

# system_message = (
#     "You are an interview coach for a .NET developer learning Python. "
#     "Answer in at most 3 short bullet points, in simple English."
# )

# response = client.chat.completions.create(
#     model=deployment,
#     messages=[
#         {"role": "system", "content": system_message},
#         {"role": "user", "content": "What is a Python virtual environment?"},
#     ],
#     max_completion_tokens=500,
# )

# print(response.choices[0].message.content)
# print(f"Finish reason: {response.choices[0].finish_reason}")
# print(f"Total tokens:  {response.usage.total_tokens}")

# # Experiment: does this model accept a temperature setting?
# try:
#     response = client.chat.completions.create(
#         model=deployment,
#         messages=[{"role": "user", "content": "Suggest a name for a Python study group."}],
#         temperature=0.2,
#     )
#     print(response.choices[0].message.content)
# except BadRequestError as e:
#     print(f"Temperature rejected: {e}")
    
# endregion

system_message = (
    "You are a friendly Python tutor for a .NET developer. "
    "Keep answers short: at most 4 sentences."
)

history = [{"role": "system", "content": system_message}]

print("Python tutor chatbot. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ("exit", "quit"):
        print("Goodbye!")
        break
    if not user_input:
        continue

    history.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=deployment,
            messages=history,
            max_completion_tokens=800,
        )
    except APIError as e:
        print(f"Error: {e}")
        history.pop()          # remove the question that failed
        continue

    answer = response.choices[0].message.content
    history.append({"role": "assistant", "content": answer})

    print(f"Bot: {answer}")
    print(f"     (tokens this turn: {response.usage.total_tokens})\n")

# region ***************** Chatbot with history **********************

# endregion