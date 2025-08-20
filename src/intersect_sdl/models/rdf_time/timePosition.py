from typing import Any

from pydantic import AnyHttpUrl, ConfigDict, Field, model_validator
from rdflib import TIME

from intersect_sdl.rdf import RDFModel


class TimePosition(RDFModel):
    """
    A temporal position described using either a (nominal) value from an ordinal reference system,
    or a (numeric) value in a temporal coordinate system.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/owl-time/",
            "$namespace": str(TIME),
            "$IRI": TIME.TimePosition,
            "$prefix": "time",
        }
    )
    nominalPosition: str = Field(
        default=None,
        description="The (nominal) value indicating temporal position in an ordinal reference "
        "system",
        json_schema_extra={"rdf_term": TIME.nominalPosition, "rdf_type": "xsd:string"},
    )
    numericPosition: float = Field(
        default=None,
        description="The (numeric) value indicating position within a temporal coordinate "
        "system",
        json_schema_extra={"rdf_term": TIME.numericPosition, "rdf_type": "xsd:decimal"},
    )
    hasTRS: AnyHttpUrl = Field(
        description="The temporal reference system used by a temporal position or extent "
        "description",
        json_schema_extra={"rdf_term": TIME.hasTRS, "rdf_type": "uri"},
    )

    @model_validator(mode="before")
    @classmethod
    def validate(cls, data: dict) -> dict[str, Any]:
        if data.get("nominalPosition") and data.get("numericPosition"):
            raise ValueError(
                "Expected only one, either `nominalPosition` or `numericPosition`, both were provided"
            )
        elif (
            data.get("nominalPosition") is None and data.get("numericPosition") is None
        ):
            raise ValueError(
                "Either `nominalPosition` or `numericPosition` should be provided"
            )
        return data
