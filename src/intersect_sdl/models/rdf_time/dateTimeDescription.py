from typing import Literal as typingLiteral
from typing import Union

from pydantic import ConfigDict, Field, field_validator
from rdflib import TIME, URIRef

from intersect_sdl.rdf import year_pattern

from .constants import GREG_URL, DayOfWeek, MonthOfYear
from .generalDateTimeDescription import GeneralDateTimeDescription


class DateTimeDescription(GeneralDateTimeDescription):
    """
    Description of date and time structured with separate values for the various elements of a calendar-clock system.
    The temporal reference system is fixed to Gregorian Calendar, and the range of year, month, day properties
    restricted to corresponding XML Schema types xsd:gYear, xsd:gMonth and xsd:gDay, respectively.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/owl-time/",
            "$namespace": str(TIME),
            "$IRI": TIME.DateTimeDescription,
            "$prefix": "time",
        }
    )

    hasTRS: typingLiteral["GREG_URL"] = Field(
        default=GREG_URL,
        description="The temporal reference system used by a temporal position or "
        "extent description",
        json_schema_extra=dict(rdf_term=TIME.hasTRS, rdf_type="uri"),
    )

    year: str = Field(
        default=None,
        description="Year position in a calendar-clock system. The range of this property is not "
        "specified, so can be replaced by any specific representation of a calendar year "
        "from any calendar.",
        pattern=year_pattern,
        json_schema_extra=dict(rdf_term=TIME.year, rdf_type="xsd:gYear"),
    )
    month: str = Field(
        default=None,
        description="Month position in a calendar-clock system. The range of this property is not "
        "specified, so can be replaced by any specific representation of a calendar month "
        "from any calendar.",
        pattern=r"--(0[1-9]|1[0-2])(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?",
        json_schema_extra=dict(rdf_term=TIME.month, rdf_type="xsd:gMonth"),
    )
    day: str = Field(
        default=None,
        description="Day position in a calendar-clock system. The range of this property is not "
        "specified, so can be replaced by any specific representation of a calendar day from "
        "any calendar.",
        pattern=r"---(0[1-9]|[12][0-9]|3[01])(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?",
        json_schema_extra=dict(rdf_term=TIME.day, rdf_type="xsd:gDay"),
    )

    hour: int = Field(
        default=None,
        description="Hour position in a calendar-clock system",
        le=23,
        ge=0,
        json_schema_extra=dict(rdf_term=TIME.hour, rdf_type="xsd:nonNegativeInteger"),
    )
    minute: int = Field(
        default=None,
        description="Minute position in a calendar-clock system",
        le=59,
        ge=0,
        json_schema_extra=dict(rdf_term=TIME.minute, rdf_type="xsd:nonNegativeInteger"),
    )
    second: float = Field(
        default=None,
        description="Second position in a calendar-clock system.",
        ge=0,
        lt=60,
        json_schema_extra=dict(rdf_term=TIME.second, rdf_type="xsd:decimal"),
    )
    week: int = Field(
        default=None,
        description="Week number within the year.",
        le=53,
        ge=1,
        json_schema_extra=dict(rdf_term=TIME.week, rdf_type="xsd:nonNegativeInteger"),
    )
    dayOfYear: int = Field(
        default=None,
        description="The number of the day within the year",
        ge=1,
        le=366,
        json_schema_extra=dict(
            rdf_term=TIME.dayOfYear, rdf_type="xsd:nonNegativeInteger"
        ),
    )
    dayOfWeek: DayOfWeek = Field(
        default=None,
        description="The day of week, whose value is a member of the class time:DayOfWeek",
        json_schema_extra=dict(rdf_term=TIME.dayOfWeek, rdf_type="uri"),
    )
    monthOfYear: MonthOfYear = Field(
        default=None,
        description="The month of the year, whose value is a member of the class "
        "time:MonthOfYear",
        json_schema_extra=dict(rdf_term=TIME.monthOfYear, rdf_type="uri"),
    )

    @field_validator("dayOfWeek", "monthOfYear", mode="before")
    @classmethod
    def force_uriref(cls, value: Union[str, DayOfWeek, MonthOfYear]) -> URIRef:
        """
        In case data is provided as json URIRef references are strings, they are converted to URIRef before
         type/values checks on model instantiation
        """
        if isinstance(value, str):
            return URIRef(value)
        else:
            return value
