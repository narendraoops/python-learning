import os
from dotenv import load_dotenv

# Read the .env file and load its values as environment variables
load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
api_key = os.getenv("AZURE_OPENAI_API_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")

print(f"Endpoint:   {endpoint}")
print(f"Deployment: {deployment}")
print(f"Key loaded: {api_key is not None}")   # never print the key itself