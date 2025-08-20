from pydantic import computed_field
from pydantic_settings import BaseSettings


class BrokerSettings(BaseSettings):
    user: str = "user"
    password: str = "password"
    hostname: str = "rabbit"
    port: int = 5672

    @computed_field
    @property
    def url(self) -> str:
        return f"amqp://{self.user}:{self.password}@{self.hostname}:{self.port}/"
