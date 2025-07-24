import re
from typing import List, Union

from pydantic import AnyHttpUrl, AnyUrl, ConfigDict, Field, field_validator
from pydantic.networks import validate_email
from rdflib import Namespace

from intersect_sdl.rdf import LiteralField, RDFModel

VCARD = Namespace("http://www.w3.org/2006/vcard/ns#")


class VCard(RDFModel):
    """
    The vCard class is equivalent to the new Kind class, which is the parent for the four explicit types
    of vCards (Individual, Organization, Location, Group)
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/vcard-rdf/",
            "$namespace": str(VCARD),
            "$IRI": VCARD.Kind,
            "$prefix": "v",
        }
    )

    hasEmail: List[AnyUrl] = Field(
        default=None,
        description="The email address as a mailto URI",
        json_schema_extra=dict(rdf_term=VCARD.hasEmail, rdf_type="uri"),
    )
    full_name: List[Union[str, LiteralField]] = Field(
        default=None,
        description="The full name of the object (as a single string). "
        "This is the only mandatory property.",
        json_schema_extra=dict(rdf_term=VCARD.fn, rdf_type="rdfs_literal"),
    )
    hasUID: AnyHttpUrl = Field(
        description="A unique identifier for the object",
        json_schema_extra=dict(rdf_term=VCARD.hasUID, rdf_type="uri"),
    )

    @classmethod
    def _convert_to_mailto(cls, value: str) -> AnyUrl:
        mail_part = value
        if value.startswith("mailto:"):
            mail_part = re.split(r":|\//", value)[-1]
        mail_part = validate_email(mail_part)[1]
        return AnyUrl(f"mailto:{mail_part}")

    @field_validator("hasEmail", mode="before")
    @classmethod
    def _validate_email(cls, value: Union[str, AnyUrl]) -> List[AnyUrl]:
        """
        Checks if provided value is a valid email or mailto URI, fulfills an email to mailto URI
        """
        if not isinstance(value, list):
            value = [value]
        new_list = [cls._convert_to_mailto(item) for item in value]
        return new_list
