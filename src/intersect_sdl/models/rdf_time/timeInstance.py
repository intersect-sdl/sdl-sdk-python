from datetime import date
from typing import Any, Dict

from loguru import logger
from pydantic import (AwareDatetime, ConfigDict, Field, NaiveDatetime,
                      model_validator)
from rdflib import TIME

from intersect_sdl.rdf import RDFModel, year_month_pattern, year_pattern

from .generalDateTimeDescription import GeneralDateTimeDescription
from .timePosition import TimePosition


class TimeInstance(RDFModel):
    """A temporal entity with zero extent or duration"""

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/owl-time/",
            "$namespace": str(TIME),
            "$IRI": TIME.Instant,
            "$prefix": "time",
        }
    )

    inXSDDate: date = Field(
        default=None,
        description="Position of an instant, expressed using xsd:date",
        json_schema_extra=dict(rdf_term=TIME.inXSDDate, rdf_type="xsd:date"),
    )
    inXSDDateTime: NaiveDatetime = Field(
        default=None,
        description="(deprecated) Position of an instant, expressed using "
        "xsd:dateTime",
        json_schema_extra=dict(rdf_term=TIME.inXSDDateTime, rdf_type="xsd:dateTime", deprecated=True),
    )
    inXSDDateTimeStamp: AwareDatetime = Field(
        default=None,
        description="Position of an instant, expressed using xsd:dateTimeStamp, "
        "in which the time-zone field is mandatory",
        json_schema_extra=dict(
            rdf_term=TIME.inXSDDateTimeStamp, rdf_type="xsd:dateTimeStamp"
        ),
    )
    inXSDgYear: str = Field(
        default=None,
        description="Position of an instant, expressed using xsd:gYear",
        pattern=year_pattern,
        json_schema_extra=dict(rdf_term=TIME.inXSDgYear, rdf_type="xsd:gYear"),
    )
    inXSDgYearMonth: str = Field(
        default=None,
        description="Position of an instant, expressed using xsd:gYearMonth",
        pattern=year_month_pattern,
        json_schema_extra=dict(
            rdf_term=TIME.inXSDgYearMonth, rdf_type="xsd:gYearMonth"
        ),
    )
    inTimePosition: TimePosition = Field(
        default=None,
        description="Position of an instant, expressed as a temporal coordinate or "
        "nominal val",
        json_schema_extra=dict(
            rdf_term=TIME.inTimePosition, rdf_type=TIME.TimePosition
        ),
    )
    inDateTime: GeneralDateTimeDescription = Field(
        default=None,
        description="Position of an instant, expressed using a structured "
        "description",
        json_schema_extra=dict(
            rdf_term=TIME.inDateTime, rdf_type=TIME.GeneralDateTimeDescription
        ),
    )

    @model_validator(mode="before")
    @classmethod
    def warn_deprecated(cls, data: Dict) -> Dict[str, Any]:
        if data.get("inXSDDateTime"):
            logger.warning(
                "'inXSDDateTime' is deprecated, consider using `inXSDDateTimeStamp` instead"
            )
        return data

    @model_validator(mode="before")
    @classmethod
    def validate(cls, data: Dict) -> Dict[str, Any]:
        if len(data) > 1:
            raise ValueError(
                "'inXSDDate', 'inXSDDateTime' (deprecated), 'inXSDDateTimeStamp', 'inXSDgYear', "
                "'inXSDgYearMonth', 'inTimePosition', and 'inDateTime' are alternative ways to describe "
                "the temporal position of an Instant, only one should be provided"
            )
        return data
