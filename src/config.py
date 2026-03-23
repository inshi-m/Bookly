from pydantic_settings import BaseSettings , SettingsConfigDict
class Settings(BaseSettings):
    DATABASE_URL: str

    model_config = SettingsConfigDict(
        env_file=".env", #so it knows where our env fil exists
        extra="ignore" #ignore any extra attributes
    )

config = Settings()