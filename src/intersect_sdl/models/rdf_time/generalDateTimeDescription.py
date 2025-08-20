from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib import TIME

from intersect_sdl.rdf import RDFModel


class GeneralDateTimeDescription(RDFModel):
    """
    Description of date and time structured with separate values for the various elements of a calendar-clock system
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/owl-time/",
            "$namespace": str(TIME),
            "$IRI": TIME.GeneralDateTimeDescription,
            "$prefix": "time",
        }
    )
    timeZone: AnyHttpUrl = Field(
        default=None,
        description="The time zone for clock elements in the temporal position",
        json_schema_extra={"rdf_term": TIME.timeZone, "rdf_type": "uri"},
    )
    unitType: AnyHttpUrl = Field(
        description="The temporal unit which provides the precision of a date-time value or "
        "scale of a temporal extent",
        json_schema_extra={"rdf_term": TIME.unitType, "rdf_type": "uri"},
    )
    hasTRS: AnyHttpUrl = Field(
        description="The temporal reference system used by a temporal position or extent "
        "description",
        json_schema_extra={"rdf_term": TIME.hasTRS, "rdf_type": "uri"},
    )
    year: str = Field(
        default=None,
        description="Year position in a calendar-clock system. The range of this property is not "
        "specified, so can be replaced by any specific representation of a calendar year "
        "from any calendar.",
        json_schema_extra={"rdf_term": TIME.year, "rdf_type": "xsd:gYear"},
    )
    month: str = Field(
        default=None,
        description="Month position in a calendar-clock system. The range of this property is not "
        "specified, so can be replaced by any specific representation of a calendar month "
        "from any calendar.",
        json_schema_extra={"rdf_term": TIME.month, "rdf_type": "xsd:gMonth"},
    )
    day: str = Field(
        default=None,
        description="Day position in a calendar-clock system. The range of this property is not "
        "specified, so can be replaced by any specific representation of a calendar day from "
        "any calendar.",
        json_schema_extra={"rdf_term": TIME.day, "rdf_type": "xsd:gDay"},
    )
    hour: int = Field(
        default=None,
        description="Hour position in a calendar-clock system",
        ge=0,
        json_schema_extra={"rdf_term": TIME.hour, "rdf_type": "xsd:nonNegativeInteger"},
    )
    minute: int = Field(
        default=None,
        description="Minute position in a calendar-clock system",
        ge=0,
        json_schema_extra={"rdf_term": TIME.minute, "rdf_type": "xsd:nonNegativeInteger"},
    )
    second: float = Field(
        default=None,
        description="Second position in a calendar-clock system.",
        json_schema_extra={"rdf_term": TIME.second, "rdf_type": "xsd:decimal"},
    )
    week: int = Field(
        default=None,
        description="Week number within the year.",
        ge=0,
        json_schema_extra={"rdf_term": TIME.week, "rdf_type": "xsd:nonNegativeInteger"},
    )
    dayOfYear: int = Field(
        default=None,
        description="The number of the day within the year",
        ge=0,
        json_schema_extra={
            "rdf_term": TIME.dayOfYear, "rdf_type": "xsd:nonNegativeInteger"
        },
    )
    dayOfWeek: AnyHttpUrl = Field(
        default=None,
        description="The day of week, whose value is a member of the class time:DayOfWeek",
        json_schema_extra={"rdf_term": TIME.dayOfWeek, "rdf_type": "uri"},
    )
    monthOfYear: AnyHttpUrl = Field(
        default=None,
        description="The month of the year, whose value is a member of the class "
        "time:MonthOfYear",
        json_schema_extra={"rdf_term": TIME.monthOfYear, "rdf_type": "uri"},
    )
