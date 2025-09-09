import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Retrieve the environment variables using os.getenv()
api_key = os.getenv("API_KEY")
database_url = os.getenv("DATABASE_URL")

print(f"API Key: {api_key}")
print(f"Database URL: {database_url}")

# You can also provide a default value if the variable is not found
default_value_example = os.getenv("NON_EXISTENT_VAR", "default_value")
print(f"Non-existent variable with default: {default_value_example}")
