from pathlib import Path
from typing import List, Union

from pydantic import (AnyHttpUrl, AwareDatetime, ConfigDict, Field,
                      NaiveDatetime)
from rdflib import PROV

from intersect_sdl.rdf import RDFModel

from .association import Association
from .end import End
from .start import Start


class Activity(RDFModel):
    """
    An activity is something that occurs over a period of time and acts upon or with entities; it may include
    consuming, processing, transforming, modifying, relocating, using, or generating entities.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/prov-o/",
            "$namespace": str(PROV),
            "$IRI": PROV.Activity,
            "$prefix": "prov",
        }
    )

    generated: List[AnyHttpUrl] = Field(
        default=None,
        description="Generation is the completion of production of a new entity by an activity. This entity did not "
        "exist before generation and becomes available for usage after this generation.",
        json_schema_extra=dict(rdf_term=PROV.generated, rdf_type="uri"),
    )
    qualifiedAssociation: List[Union[AnyHttpUrl, Association]] = Field(
        default=None,
        description="An activity association is an assignment of responsibility to an agent for an activity, "
        "indicating that the agent had a role in the activity. It further allows for a plan to be "
        "specified, which is the plan intended by the agent to achieve some goals in the context of this "
        "activity.",
        json_schema_extra=dict(rdf_term=PROV.qualifiedQuotation, rdf_type="uri"),
    )
    wasAssociatedWith: AnyHttpUrl = Field(
        default=None,
        description="An activity association is an assignment of responsibility to an agent for an activity, "
        "indicating that the agent had a role in the activity. It further allows for a plan to be "
        "specified, which is the plan intended by the agent to achieve some goals in the context of this "
        "activity.",
        json_schema_extra=dict(rdf_term=PROV.wasAssociatedWith, rdf_type="uri"),
    )
    qualifiedEnd: End = Field(
        default=None,
        description="End is when an activity is deemed to have been ended by an entity, known as trigger. "
        "The activity no longer exists after its end. Any usage, generation, or invalidation involving "
        "an activity precedes the activity's end. An end may refer to a trigger entity that terminated "
        "the activity, or to an activity, known as ender that generated the trigger.",
        json_schema_extra=dict(rdf_term=PROV.qualifiedEnd, edf_type=PROV.End),
    )
    wasEndedBy: AnyHttpUrl = Field(
        default=None,
        description="End is when an activity is deemed to have been ended by an entity, known as trigger. "
        "The activity no longer exists after its end. Any usage, generation, or invalidation involving an "
        "activity precedes the activity's end. An end may refer to a trigger entity that terminated "
        "the activity, or to an activity, known as ender that generated the trigger.",
        json_schema_extra=dict(rdf_term=PROV.wasEndedBy, rdf_type="uri"),
    )
    qualifiedUsage: List[AnyHttpUrl] = Field(
        default=None,
        description="Usage is the beginning of utilizing an entity by an activity. "
        "Before usage, the activity had not begun to utilize this entity and could not have been affected "
        "by the entity.",
        json_schema_extra=dict(rdf_term=PROV.qualifiedUsage, rdf_type="uri"),
    )
    used: AnyHttpUrl = Field(
        default=None,
        description="Usage is the beginning of utilizing an entity by an activity. Before usage, the activity had not "
        "begun to utilize this entity and could not have been affected by the entity.",
        json_schema_extra=dict(rdf_term=PROV.used, rdf_type="uri"),
    )
    invalidated: List[AnyHttpUrl] = Field(
        default=None,
        description="Invalidation is the start of the destruction, cessation, or expiry of an existing entity by "
        "an activity. The entity is no longer available for use (or further invalidation) after "
        "invalidation. Any generation or usage of an entity precedes its invalidation.",
        json_schema_extra=dict(rdf_term=PROV.invalidated, rdf_type="uri"),
    )
    endedAtTime: Union[AwareDatetime, NaiveDatetime] = Field(
        default=None,
        description="End is when an activity is deemed to have been ended by an entity, known as trigger. "
        "The activity no longer exists after its end. Any usage, generation, or invalidation "
        "involving an activity precedes the activity's end. An end may refer to a trigger entity that "
        "terminated the activity, or to an activity, known as ender that generated the trigger.",
        json_schema_extra=dict(rdf_term=PROV.endedAtTime, rdf_type="xsd:dateTime"),
    )
    qualifiedStart: Start = Field(
        default=None,
        description="Start is when an activity is deemed to have been started by an entity, known as trigger. "
        "The activity did not exist before its start. Any usage, generation, or invalidation involving "
        "an activity follows the activity's start. A start may refer to a trigger entity that set off "
        "the activity, or to an activity, known as starter, that generated the trigger.",
        json_schema_extra=dict(rdf_term=PROV.qualifiedStart, rdf_type=PROV.Start),
    )
    wasInformedBy: List[AnyHttpUrl] = Field(
        default=None,
        description="Communication is the exchange of an entity by two activities, one activity using the entity "
        "generated by the other.",
        json_schema_extra=dict(rdf_term=PROV.wasInformedBy, rdf_type="uri"),
    )
    wasStartedBy: AnyHttpUrl = Field(
        default=None,
        description="Start is when an activity is deemed to have been started by an entity, known as trigger. "
        "The activity did not exist before its start. Any usage, generation, or invalidation involving an "
        "activity follows the activity's start. A start may refer to a trigger entity that set off "
        "the activity, or to an activity, known as starter, that generated the trigger.",
        json_schema_extra=dict(rdf_term=PROV.wasStartedBy, rdf_type="uri"),
    )
    startedAtTime: Union[AwareDatetime, NaiveDatetime] = Field(
        default=None,
        description="Start is when an activity is deemed to have been started by an entity, known as trigger. "
        "The activity did not exist before its start. Any usage, generation, or invalidation involving an "
        "activity follows the activity's start. A start may refer to a trigger entity that set off"
        " the activity, or to an activity, known as starter, that generated the trigger.",
        json_schema_extra=dict(rdf_term=PROV.startedAtTime, rdf_type="xsd:dateTime"),
    )
    qualifiedCommunication: List[AnyHttpUrl] = Field(
        default=None,
        description="Communication is the exchange of an entity by two activities, one activity using the entity "
        "generated by the other.",
        json_schema_extra=dict(rdf_term=PROV.qualifiedCommunication, rdf_type="uri"),
    )
    wasInfluencedBy: List[AnyHttpUrl] = Field(
        default=None,
        description="Influence is the capacity of an entity, activity, or agent to have an effect on the character, "
        "development, or behavior of another by means of usage, start, end, generation, invalidation, "
        "communication, derivation, attribution, association, or delegation.",
        json_schema_extra=dict(rdf_term=PROV.wasInfluencedBy, rdf_type="uri"),
    )
    qualifiedInfluence: List[AnyHttpUrl] = Field(
        default=None,
        description="Influence is the capacity of an entity, activity, or agent to have an effect on the character, "
        "development, or behavior of another by means of usage, start, end, generation, invalidation, "
        "communication, derivation, attribution, association, or delegation.",
        json_schema_extra=dict(rdf_term=PROV.qualifiedInfluence, rdf_type="uri"),
    )
    atLocation: AnyHttpUrl = Field(
        default=None,
        description="A location can be an identifiable geographic place (ISO 19112), but it can also be a "
        "non-geographic place such as a directory, row, or column. As such, there are numerous ways in "
        "which location can be expressed, such as by a coordinate, address, landmark, and so forth.",
        json_schema_extra=dict(rdf_term=PROV.atLocation, rdf_type="uri"),
    )
