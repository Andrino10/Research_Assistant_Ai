from dotenv import load_dotenv
load_dotenv()

import os

print("===== LANGSMITH TEST =====")
print()

print("API KEY:")
print(os.getenv("LANGCHAIN_API_KEY"))

print()

print("PROJECT:")
print(os.getenv("LANGCHAIN_PROJECT"))

print()

print("TRACING:")
print(os.getenv("LANGCHAIN_TRACING_V2"))