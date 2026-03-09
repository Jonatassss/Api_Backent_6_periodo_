from pydantic import BaseModel


class Settings(BaseModel):
    database_url: str = "sqlite:///./studymanager.db"


settings = Settings()
