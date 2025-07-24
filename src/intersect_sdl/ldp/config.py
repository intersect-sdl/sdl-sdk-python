from typing import List
from pydantic_settings import BaseSettings


class LDPSettings(BaseSettings):
    base_uri: str = "http://localhost:8000/"
    default_container_type: str = "ldp:BasicContainer"
    enable_etag: bool = True
    enable_provenance: bool = True
    supported_formats: List[str] = [
        "text/turtle",
        "application/ld+json",
        "application/rdf+xml",
    ]

    class Config:
        env_prefix = "LDP_"
