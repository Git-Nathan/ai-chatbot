from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    google_api_key: str

    # This tells Python to look for a .env file
    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()
