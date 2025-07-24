""" Model class for an INTERSECT Task
"""

from typing import Any, Dict, List, Optional

from jsonschema import Draft202012Validator as SchemaValidator
from pydantic import BaseModel, ConfigDict, Field, validator

from .model_base import fill_default_from_schema


class Task(BaseModel):
    """
    Each task represents a single call to an INTERSECT system.
    """

    system_name: str = Field(min_length=1)
    """
    The name of the system which will be used for the task

    (TODO do we want to use a system UUID here instead?)
    """
    argument_schema: Optional[Dict[str, Any]] = Field(default=None)
    """
    schema for the arguments

    TODO we want to have more extensive validation of this on the backend.
    Note that we are NOT validating this here right now, as it makes no sense given the workflow.
    When the dashboard-service and resource-service are refactored into one unit, we'll probably
    want to validate this here (using an identical validator to what the SDK uses).
    """
    # note that this property must come AFTER argument_schema in the class definition
    # because the @validator function of arguments depends on argument_schema
    arguments: Any = Field(default={})
    """
    Additional arguments provided to the system via message
    """
    dependencies: List[str] = Field(default=[])
    """
    List of task names this task is dependant on
    """
    completed: bool = Field(default=False)
    """
    has the task been completed yet - experiment-controller should notify
    dashboard-service via message
    """
    # (TODO: this should NOT be modifiable via POST)
    # (TODO: maybe expand this field into an enum of states (i.e. DRAFT, IN_PROGRESS, COMPLETED))
    objectives: Dict[str, Any] = Field(default={})
    """
    objectives per task (dynamic map)
    """
    # TODO probably need permissions per-task

    @validator("arguments")
    def _arguments_match_schema(cls, arguments: Optional[Dict], values):
        schema = values["argument_schema"]
        if schema is None:
            if not arguments:
                return arguments
            raise ValueError("Arguments should be null if schema is null")

        if not arguments:
            raise ValueError("Arguments should be defined if schema is defined")
        resolved_arguments = fill_default_from_schema(
            arguments,
            schema,
        )

        validator = SchemaValidator(schema)
        errors: List[str] = []

        for _error in validator.iter_errors(resolved_arguments):
            errors.append(f"{_error.json_path} : {_error.message}")

        if errors:
            errStr = "\n    ".join(errors)
            raise ValueError(
                f"Schema validation error: arguments do not match schema: \n    {errStr}"
            )

        return resolved_arguments

    model_config = ConfigDict(
        extra="ignore",
    )