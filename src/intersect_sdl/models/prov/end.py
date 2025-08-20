from pydantic import ConfigDict
from rdflib import PROV

from .entityInfluence import EntityInfluence
from .instantaneousEvent import InstantaneousEvent


class End(InstantaneousEvent, EntityInfluence):
    """
    End is when an activity is deemed to have been ended by an entity, known as trigger. The activity no longer exists
    after its end. Any usage, generation, or invalidation involving an activity precedes the activity's end.
    An end may refer to a trigger entity that terminated the activity, or to an activity, known as ender that generated
    the trigger.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/prov-o/",
            "$namespace": str(PROV),
            "$IRI": PROV.End,
            "$prefix": "prov",
        }
    )
