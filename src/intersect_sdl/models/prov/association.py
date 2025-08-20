from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib import PROV

from intersect_sdl.rdf import RDFModel


class Association(RDFModel):
    """
    An activity association is an assignment of responsibility to an agent for an activity, indicating that the agent
    had a role in the activity. It further allows for a plan to be specified, which is the plan intended by the agent
    to achieve some goals in the context of this activity.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/prov-o/",
            "$namespace": str(PROV),
            "$IRI": PROV.Association,
            "$prefix": "prov",
        }
    )

    hadPlan: AnyHttpUrl = Field(
        default=None,
        description="A plan is an entity that represents a set of actions or steps intended by one or more agents to "
        "achieve some goals.",
        json_schema_extra={"rdf_term": PROV.hadPlan, "rdf_type": "uri"},
    )
    hadRole: AnyHttpUrl = Field(
        default=None,
        description="A role is the function of an entity or agent with respect to an activity, in the context of "
        "a usage, generation, invalidation, association, start, and end.",
        json_schema_extra={"rdf_term": PROV.hadRole, "rdf_type": "uri"},
    )
    agent: AnyHttpUrl = Field(
        default=None,
        description="The prov:agent property references an prov:Agent which influenced a resource. "
        "This property applies to an prov:AgentInfluence, which is given by a subproperty of "
        "prov:qualifiedInfluence from the influenced prov:Entity, prov:Activity or prov:Agent.",
        json_schema_extra={"rdf_term": PROV.Agent, "rdf_type": "uri"},
    )
