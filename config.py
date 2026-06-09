from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # broker settings
    KAFKA_URL: str = "localhost:29092"
    TASKS_TOPIC_NAME: str = "task_events"
    NOTES_TOPIC_NAME: str = "note_events"
    CLIENT_ID: str = "notifier"

    # tg notify settings
    BOT_TOKEN: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
