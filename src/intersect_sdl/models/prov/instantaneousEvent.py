from typing import Union

from pydantic import (AnyHttpUrl, AwareDatetime, ConfigDict, Field,
                      NaiveDatetime)
from rdflib import PROV

from intersect_sdl.rdf import RDFModel


class InstantaneousEvent(RDFModel):
    """
    The PROV data model is implicitly based on a notion of instantaneous events (or just events), that mark
    transitions in the world. Events include generation, usage, or invalidation of entities, as well as starting or
    ending of activities. This notion of event is not first-class in the data model, but it is useful for explaining
    its other concepts and its semantics.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/prov-o/",
            "$namespace": str(PROV),
            "$IRI": PROV.InstantaneousEvent,
            "$prefix": "prov",
        }
    )

    atTime: Union[NaiveDatetime, AwareDatetime] = Field(
        default=None,
        description="The PROV data model is implicitly based on a notion of instantaneous events (or just events), "
        "that mark transitions in the world. Events include generation, usage, or invalidation of entities,"
        " as well as starting or ending of activities. This notion of event is not first-class in the data "
        "model, but it is useful for explaining its other concepts and its semantics.",
        json_schema_extra=dict(
            rdf_term=PROV.InstantaneousEvent, rdf_type="xsd:dateTime"
        ),
    )
    hadRole: AnyHttpUrl = Field(
        default=None,
        description="A role is the function of an entity or agent with respect to an activity, in the context of "
        "a usage, generation, invalidation, association, start, and end.",
        json_schema_extra=dict(rdf_term=PROV.hadRole, rdf_type="uri"),
    )
    atLocation: AnyHttpUrl = Field(
        default=None,
        description="A location can be an identifiable geographic place (ISO 19112), but it can also be a "
        "non-geographic place such as a directory, row, or column. As such, there are numerous ways in "
        "which location can be expressed, such as by a coordinate, address, landmark, and so forth.",
        json_schema_extra=dict(rdf_term=PROV.atLocation, rdf_type="uri"),
    )
