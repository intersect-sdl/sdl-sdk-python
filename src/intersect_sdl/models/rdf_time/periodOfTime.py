from typing import Any, Dict, Union

from pydantic import ConfigDict, Field, field_validator, model_validator
from rdflib import TIME
from rdflib.namespace import DCAT, DCTERMS

from intersect_sdl.rdf import LiteralField, RDFModel
from intersect_sdl.models.validator.forceLiteral import forceLiteralField

from .timeInstance import TimeInstance


class PeriodOfTime(RDFModel):
    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/vocab-dcat-3/#Class:Period_of_Time",
            "$namespace": str(DCTERMS),
            "$IRI": DCTERMS.PeriodOfTime,
            "$prefix": "dcterms",
        }
    )
    """
    An interval of time that is named or defined by its start and end,
    https://www.w3.org/TR/vocab-dcat-3/#Class:Period_of_Time
    """
    start_date: LiteralField = Field(
        default=None,
        description="The start of the period",
        json_schema_extra=dict(rdf_term=DCAT.startDate, rdf_type="rdfs_literal"),
    )
    end_date: LiteralField = Field(
        default=None,
        description="The end of the period",
        json_schema_extra=dict(rdf_term=DCAT.endDate, rdf_type="rdfs_literal"),
    )
    beginning: TimeInstance = Field(
        default=None,
        description="Beginning of a period or interval",
        json_schema_extra=dict(rdf_term=TIME.hasBeginning, rdf_type=TIME.Instant),
    )
    end: TimeInstance = Field(
        default=None,
        description="End of a period or interval",
        json_schema_extra=dict(rdf_term=TIME.hasEnd, rdf_type=TIME.Instant),
    )

    @field_validator("start_date", "end_date", mode="before")
    @classmethod
    def convert_to_literal(cls, value: Union[str, LiteralField]) -> LiteralField:
        return forceLiteralField(value)

    @model_validator(mode="before")
    @classmethod
    def validate(cls, data: Dict) -> Dict[str, Any]:
        if (data.get("start_date") and (data.get("beginning") or data.get("end"))) or (
            data.get("end_date") and (data.get("end") or data.get("beginning"))
        ):
            raise ValueError(
                "The start and end of the interval SHOULD be given by using properties dcat:startDate "
                "or time:hasBeginning, and dcat:endDate or time:hasEnd, respectively, see "
                "https://www.w3.org/TR/vocab-dcat-3/#Class:Period_of_Time."
            )
        return data
