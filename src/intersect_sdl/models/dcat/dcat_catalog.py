from typing import List, NewType, Union

from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib.namespace import DCAT, FOAF

from intersect_sdl.rdf import RDFModel
from intersect_sdl.namespaces.DCAT import DCATv3

from .dcat_dataservice import DataService
from .dcat_dataset import DCATDataset
from .dcat_resource import DCATResource

# Need to forward declare the class, so we can use it within the class
DCATCatalog = NewType("DCATCatalog", RDFModel)


class DCATCatalog(DCATDataset):
    """A curated collection of metadata about resources."""

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/vocab-dcat-3/",
            "$namespace": str(DCAT),
            "$IRI": DCAT.Catalog,
            "$prefix": "dcat",
        }
    )

    catalog_record: AnyHttpUrl | None = Field(
        description="A record describing the registration of a single resource (e.g., a dataset, a data service) that "
        "is part of the catalog.",
        json_schema_extra=dict(
            rdf_term=DCAT.record,
            rdf_type="uri",
        ),
        default=None,
    )
    dataset: List[Union[AnyHttpUrl, DCATDataset]] | None = Field(
        default=None,
        description="A dataset that is listed in the catalog.",
        json_schema_extra=dict(rdf_term=DCAT.dataset, rdf_type="uri"),
    )
    service: List[Union[AnyHttpUrl, DataService]] | None = Field(
        default=None,
        description="A service that is listed in the catalog.",
        json_schema_extra=dict(rdf_term=DCAT.service, rdf_type="uri"),
    )
    catalog: List[Union[AnyHttpUrl, DCATCatalog]] | None = Field(
        default=None,
        description="A catalog that is listed in the catalog.",
        json_schema_extra=dict(rdf_term=DCAT.catalog, rdf_type="uri"),
    )
    homepage: AnyHttpUrl | None = Field(
        default=None,
        description="A homepage of the catalog (a public Web document usually available in HTML).",
        json_schema_extra=dict(rdf_term=FOAF.homepage, rdf_type="uri"),
    )
    """
        !note: Property added in this context in DCAT 3.
    """
    resource: List[Union[AnyHttpUrl, DCATResource]] | None = Field(
        default=None,
        description="A resource that is listed in the catalog.",
        json_schema_extra=dict(rdf_term=DCATv3.resource, rdf_type="uri"),
    )
    themes: List[AnyHttpUrl] | None = Field(
        default=None,
        description="A knowledge organization system (KOS) used to classify the resources documented in the catalog "
        "(e.g., datasets and services).",
        json_schema_extra=dict(rdf_term=DCAT.themeTaxonomy, rdf_type="uri"),
    )
