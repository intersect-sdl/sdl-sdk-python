from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib import PROV

from intersect_sdl.rdf import RDFModel


class EntityInfluence(RDFModel):
    """
    EntityInfluence is the capacity of an entity to have an effect on the character, development, or behavior of
    another by means of usage, start, end, derivation, or other.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/prov-o/",
            "$namespace": str(PROV),
            "$IRI": PROV.EntityInfluence,
            "$prefix": "prov",
        }
    )

    entity: AnyHttpUrl = Field(
        default=None,
        description="The prov:entity property references an prov:Entity which influenced a resource. This property "
        "applies to an prov:EntityInfluence, which is given by a subproperty of prov:qualifiedInfluence "
        "from the influenced prov:Entity, prov:Activity or prov:Agent.",
        json_schema_extra={"rdf_term": PROV.Entity, "rdf_type": "uri"},
    )
    hadRole: AnyHttpUrl = Field(
        default=None,
        description="A role is the function of an entity or agent with respect to an activity, in the context of "
        "a usage, generation, invalidation, association, start, and end.",
        json_schema_extra={"rdf_term": PROV.hadRole, "rdf_type": "uri"},
    )
    influencer: AnyHttpUrl = Field(
        default=None,
        description="This property is used as part of the qualified influence pattern. Subclasses of prov:Influence "
        "use these subproperties to reference the resource (Entity, Agent, or Activity) whose influence is "
        "being qualified.",
        json_schema_extra={"rdf_term": PROV.influencer, "rdf_type": "uri"},
    )
    hadActivity: AnyHttpUrl = Field(
        default=None,
        description="An activity is something that occurs over a period of time and acts upon or with entities; "
        "it may include consuming, processing, transforming, modifying, relocating, using, or generating "
        "entities.",
        json_schema_extra={"rdf_term": PROV.hadActivity, "rdf_type": "uri"},
    )
