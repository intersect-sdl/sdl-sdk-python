from abc import ABCMeta
from datetime import date, datetime

from pydantic import AnyHttpUrl, AwareDatetime, ConfigDict, Field, NaiveDatetime
from rdflib.namespace import DCAT, DCTERMS, ODRL2

from intersect_sdl.models.odrl import ODRLPolicy
from intersect_sdl.namespaces.DCAT import DCATv3
from intersect_sdl.rdf import LiteralField, RDFModel

from .dcat_resource import AccessRights


class Distribution(RDFModel, metaclass=ABCMeta):
    """A curated collection of metadata about resources."""

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/vocab-dcat-3/",
            "$namespace": str(DCAT),
            "$IRI": DCAT.Distribution,
            "$prefix": "dcat",
        }
    )

    access_rights: AccessRights = Field(
        default=None,
        description="Information about who can access the resource or an indication of its security status.",
        json_schema_extra={"rdf_term": DCTERMS.accessRights, "rdf_type": "uri"},
    )
    access_url: AnyHttpUrl = Field(
        default=None,
        description="A URL of the resource that gives access to a distribution of the dataset. E.g., landing page, feed, SPARQL endpoint.",
        json_schema_extra={"rdf_term": DCATv3.accessURL, "rdf_type": "uri"},
    )
    access_service: AnyHttpUrl = Field(
        default=None,
        description="A data service that gives access to the distribution of the dataset",
        json_schema_extra={"rdf_term": DCATv3.accessService, "rdf_type": "uri"},
    )
    byte_size: AnyHttpUrl = Field(
        default=None,
        description="The size of a distribution in bytes.",
        json_schema_extra={"rdf_term": DCATv3.byteSize, "rdf_type": "uri"},
    )
    compression_format: AnyHttpUrl = Field(
        default=None,
        description="The size of a distribution in bytes.",
        json_schema_extra={"rdf_term": DCATv3.compressFormat, "rdf_type": "uri"},
    )
    conforms_to: AnyHttpUrl = Field(
        default=None,
        description="An established standard to which the described resource conforms.",
        json_schema_extra={"rdf_term": DCTERMS.conformsTo, "rdf_type": "uri"},
    )
    description: list[LiteralField] = Field(
        description="A free-text account of the resource.",
        json_schema_extra={"rdf_term": DCTERMS.description, "rdf_type": "literal"},
    )
    download_url: AnyHttpUrl = Field(
        default=None,
        description="The URL of the downloadable file in a given format. E.g., CSV file or RDF file."
        "The format is indicated by the distribution's dcterms:format and/or dcat:mediaType",
        json_schema_extra={"rdf_term": DCATv3.downloadURL, "rdf_type": "uri"},
    )
    has_policy: ODRLPolicy = Field(
        default=None,
        description="An ODRL conformant policy expressing the rights associated with the resource.",
        json_schema_extra={"rdf_term": ODRL2.hasPolicy, "rdf_type": "uri"},
    )
    license: AnyHttpUrl = Field(
        default=None,
        description="A legal document under which the resource is made available.",
        json_schema_extra={"rdf_term": DCTERMS.license, "rdf_type": "uri"},
    )
    media_type: LiteralField | AnyHttpUrl = Field(
        default=None,
        description="The media type of the distribution as defined by IANA [IANA-MEDIA-TYPES].",
        json_schema_extra={"rdf_term": DCATv3.mediaType, "rdf_type": "uri"},
    )
    package_format: LiteralField | AnyHttpUrl = Field(
        default=None,
        description="The package format of the distribution in which one or more data files are"
        "grouped together, e.g., to enable a set of related files to be downloaded together.",
        json_schema_extra={"rdf_term": DCATv3.packageFormat, "rdf_type": "uri"},
    )
    release_date: str | datetime | date | AwareDatetime | NaiveDatetime = Field(
        default=None,
        description="Date of formal issuance (e.g., publication) of the resource.",
        json_schema_extra={"rdf_term": DCTERMS.issued, "rdf_type": "datetime_literal"},
    )
    rights: LiteralField | AnyHttpUrl = Field(
        default=None,
        description="Information about rights held in and over the distribution. Recommended practice is to refer to "
        "a rights statement with a URI. If this is not possible or feasible, a literal value (name, label, "
        "or short text) may be provided.",
        json_schema_extra={"rdf_term": DCTERMS.rights, "rdf_type": "uri"},
    )
    spatial_resolution: LiteralField = Field(
        default=None,
        description="The minimum spatial separation resolvable in a dataset distribution, measured in meters.",
        json_schema_extra={
            "rdf_term": DCATv3.spatialResolutionInMeters, "rdf_type": "datetime_literal"
        },
    )
    temporal_resolution: LiteralField = Field(
        default=None,
        description="Minimum time period resolvable in the dataset distribution.",
        json_schema_extra={
            "rdf_term": DCAT.temporalResolution, "rdf_type": "datetime_literal"
        },
    )
    title: list[LiteralField] = Field(
        description="A name given to the resource.",
        json_schema_extra={"rdf_term": DCTERMS.title, "rdf_type": "rdfs_literal"},
    )
    update_date: str | date | AwareDatetime | NaiveDatetime = Field(
        default=None,
        description="Most recent date on which the resource was changed, updated or modified.",
        json_schema_extra={"rdf_term": DCTERMS.modified, "rdf_type": "datetime_literal"},
    )
