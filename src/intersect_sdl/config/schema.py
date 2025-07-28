from pydantic import BaseModel, Field
from typing import Optional, List


class BrokerConfig(BaseModel):
    """
    Configuration for a message broker.

    Attributes:
    -----------
    user_name : str
        Username for authenticating with the broker.
    password : str
        Password for authenticating with the broker.
    port : int
        Port number to connect to the broker.
    protocol : str
        Protocol used for broker communication (e.g., 'amqp', 'mqtt').
    """

    user_name: str = Field()
    password: str = Field()
    port: int = Field()
    protocol: str = Field()


class HierarchyConfig(BaseModel):
    """
    Configuration for organizational hierarchy levels.

    Attributes:
    -----------
    organization : str
        Name or type of the organization level (default: "organization").
    facility : str
        Name or type of the facility level (default: "facility").
    system : Optional[str]
        Name or type of the system level (default: "system").
    subsystem : Optional[str]
        Name or type of the subsystem level (default: "subsystem").
    service : Optional[str]
        Name or type of the service level (default: "service").
    """

    organization: str = Field(default="organization")
    facility: str = Field(default="facility")
    system: Optional[str] = Field(default="system")
    subsystem: Optional[str] = Field(default="subsystem")
    service: Optional[str] = Field(default="service")


class AppConfig(BaseModel):
    """
    Main application configuration.

    Attributes:
    -----------
    debug : bool
        Enable or disable debug mode (default: False).
    log_level : str
        Logging level for the application (default: "info").
    hierarchy : HierarchyConfig
        Organizational hierarchy configuration.
    brokers : List[BrokerConfig]
        List of broker configurations.
    """

    debug: bool = Field(default=False)
    log_level: str = Field(default="info")
    hierarchy: HierarchyConfig = Field(default_factory=HierarchyConfig)
    brokers: List[BrokerConfig]
