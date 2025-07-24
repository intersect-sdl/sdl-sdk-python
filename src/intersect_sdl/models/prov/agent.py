from typing import List, Union

from pydantic import ConfigDict, Field
from rdflib.namespace import DCTERMS, FOAF

from intersect_sdl.rdf import LiteralField, RDFModel


class Agent(RDFModel):
    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "http://xmlns.com/foaf/spec/",
            "$namespace": str(FOAF),
            "$IRI": FOAF.Agent,
            "$prefix": "foaf",
        }
    )

    name: List[Union[str, LiteralField]] = Field(
        description="A name of the agent",
        json_schema_extra=dict(rdf_termrdf_term=FOAF.name, rdf_type="rdfs_literal"),
    )
    identifier: Union[str, LiteralField] = Field(
        description="A unique identifier of the agent.",
        json_schema_extra=dict(
            rdf_termrdf_term=DCTERMS.identifier, rdf_type="rdfs_literal"
        ),
    )
