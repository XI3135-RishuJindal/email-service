import os

class Settings:
    def __init__(self):
        self.app_env = os.getenv("APP_ENV", "development")
        self.debug = bool(os.getenv("DEBUG", "True") == "True")
        self.sendgrid_api_key = os.getenv("SENDGRID_API_KEY")
        self.mailgun_api_key = os.getenv("MAILGUN_API_KEY")
        self.ses_api_key = os.getenv("SES_API_KEY")
        self.database_url = os.getenv("DATABASE_URL")
        self.log_level = os.getenv("LOG_LEVEL", "info")

settings = Settings()