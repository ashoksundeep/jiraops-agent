
import os
from dotenv import load_dotenv

# Load environment variables from project-root .env
load_dotenv()

class Settings:
    # Jira configuration
    JIRA_BASE_URL = os.getenv("JIRA_BASE_URL")
    JIRA_EMAIL = os.getenv("JIRA_EMAIL")
    JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")
    JIRA_PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")

    # AWS Bedrock configuration
    AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
    BEDROCK_MODEL_ID = os.getenv("BEDROCK_MODEL_ID")

    @classmethod
    def validate(cls):
        required = [
            "AWS_REGION",
            "BEDROCK_MODEL_ID",
        ]

        missing = [
            key for key in required
            if not getattr(cls, key)
        ]

        if missing:
            raise ValueError(
                f"Missing configuration: {', '.join(missing)}"
            )

        if cls.JIRA_BASE_URL:
            cls.JIRA_BASE_URL = cls.JIRA_BASE_URL.rstrip("/")

