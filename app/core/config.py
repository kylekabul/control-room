from dotenv import load_dotenv
import os

load_dotenv()  # THIS MUST RUN FIRST

class Settings:
    PROJECT_NAME = "Control Room"
    DATABASE_URL = os.getenv("DATABASE_URL")
    TIMEZONE = os.getenv("TIMEZONE", "America/New_York")

settings = Settings()

