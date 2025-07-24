from pydantic_settings import BaseSettings
from pydantic import computed_field


class BrokerSettings(BaseSettings):
    user: str = 'user'
    password: str = 'password'
    hostname: str = 'rabbit'
    port: int = 5672

    @computed_field
    @property
    def url (self) -> str:
        return f'amqp://{self.user}:' \
            f'{self.password}@' \
            f'{self.hostname}:' \
            f'{self.port}/'