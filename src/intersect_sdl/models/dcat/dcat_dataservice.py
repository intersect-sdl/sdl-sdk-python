from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib.namespace import DCAT

from .dcat_dataset import DCATDataset
from .dcat_resource import DCATResource


class DataService(DCATResource):
    """A collection of operations that provides access to one or more datasets or data processing functions."""

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/vocab-dcat-3/",
            "$namespace": str(DCAT),
            "$IRI": DCAT.DataService,
            "$prefix": "dcat",
        }
    )

    endpoint_description: list[AnyHttpUrl | DCATResource] = Field(
        default=None,
        description="A description of the services available via the end-points, including their operations, "
        "parameters etc.",
        json_schema_extra={"rdf_term": DCAT.endpointDescription, "rdf_type": "uri"},
    )
    endpoint_url: list[AnyHttpUrl | DCATResource] = Field(
        description="The root location or primary endpoint of the service (a Web-resolvable IRI).",
        json_schema_extra={"rdf_term": DCAT.endpointURL, "rdf_type": "uri"},
    )
    serves_dataset: list[AnyHttpUrl | DCATDataset] = Field(
        default=None,
        description="A collection of data that this data service can distribute.",
        json_schema_extra={"rdf_term": DCAT.servesDataset, "rdf_type": "uri"},
    )
