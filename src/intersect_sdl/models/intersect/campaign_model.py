"""Model class for an INTERSECT campaign"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, validator

from .task_model import Task


class Campaign(BaseModel):
    """
    A scientific endeavor that may consist of one or more Experiments that may
    take place sequentially or in parallel to answer a broader overarching
    scientific question.
    """

    name: str = Field(min_length=1)
    """
    name of the campaign, must be unique per user
    """
    user: str = Field(min_length=1)
    """
    user ID associated with the campaign
    (TODO this should not be in the DTO but should be in the Entity (passed through HTTP headers))
    """
    description: str | None = Field(default=None)
    """
    additional information about the campaign, for display purposes only
    """
    # NOTE: pydantic does not actually check against "minProperties",
    # but the value appears as-is in the actual schema
    tasks: dict[str, Task] = Field(minProperties=1)
    """
    action items for INTERSECT services to accomplish in the service of the broader campaign.

    Key is the task name, value are all of the task parameters
    """
    objectives: dict[str, Any] = Field(default={})
    """
    objectives for the overall campaign (dynamic map)

    (TODO global objectives not really fleshed out)
    """

    # need this validator b/c pydantic does not parse JSON-schema "minProperties" or "maxProperties"
    @validator("tasks")
    def _non_empty_dictionary(cls, v):
        if len(v) == 0:
            raise ValueError("Value must contain at least one property")
        return v

    model_config = ConfigDict(
        extra="ignore",
        schema_extra={
            "name": "Campaign 1",
            "user": "xgx",
            "description": "Campaign to analyze scattering data",
            "tasks": {
                "task1": {
                    "system_name": "nionswift",
                    "argument_schema": {
                        "title": "nionswift",
                        "description": "arguments sent to the nionswift adapter",
                        "type": "object",
                        "properties": {
                            "spectrum_size": {
                                "type": "array",
                                "items": {"type": "number", "exclusiveMinimum": 0},
                                "minItems": 2,
                                "maxItems": 2,
                                "default": [25, 25],
                            },
                            "window_size": {
                                "type": "number",
                                "exclusiveMinimum": 0,
                                "default": 16,
                            },
                            "frame_parameters": {
                                "type": "object",
                                "additionalProperties": True,
                            },
                        },
                    },
                    "arguments": {
                        "spectrum_size": [25, 25],
                        "window_size": 16,
                        "frame_parameters": {},
                    },
                    "dependencies": [],
                },
                "task2": {
                    "system_name": "edge_dgx",
                    "argument_schema": {
                        "title": "edge dgx",
                        "description": "arguments sent to the nionswift adapter",
                        "type": "object",
                        "properties": {
                            "initial_points": {
                                "type": "number",
                                "minimum": 0,
                                "default": 0,
                            }
                        },
                    },
                    "arguments": {"initial_points": 0},
                    "dependencies": ["task1"],
                },
            },
            "objectives": {"max_iterations": 1, "max_runtime": 86400},
        },
    )
