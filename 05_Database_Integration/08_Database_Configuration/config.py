"""
Environment variables are configuration values stored outside the application's source
code. They allow developers to manage sensitive information and application settings
without hardcoding them in Python files.

for example, instead of writing our PostgreSQL username and password directly in
Python, we store them in a .env file and retrieve them when the application starts.
"""
import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read environment variables
APP_NAME = os.getenv("APP_NAME")
DEBUG = os.getenv("DEBUG", "False")

DATABASE_USER = os.getenv("DATABASE_USER")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD")
DATABASE_HOST = os.getenv("DATABASE_HOST")
DATABASE_PORT = os.getenv("DATABASE_PORT")
DATABASE_NAME = os.getenv("DATABASE_NAME")

print(APP_NAME)
print(DATABASE_HOST)