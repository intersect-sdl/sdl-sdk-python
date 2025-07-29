from abc import ABCMeta

from pydantic import AnyHttpUrl, Field, ConfigDict
from rdflib import DCTERMS, RDF, RDFS
from typing import List, Union

from intersect_sdl.rdf.rdf_model import RDFModel
from intersect_sdl.namespaces import LDP


class Resource(RDFModel, metaclass=ABCMeta):
    """A HTTP-addressable resource whose lifecycle is managed by a LDP server.

    Args:
        RDFModel (_type_): _description_
        metaclass (_type_, optional): _description_. Defaults to ABCMeta.

    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "http://www.w3.org/ns/ldp#",
            "$namespace": str(LDP),
            "$IRI": LDP.Resource,
            "$prefix": "ldp",
        },
    )

    member: AnyHttpUrl | List[AnyHttpUrl] | None = Field(
        json_schema_extra={
            "default": None,
            "description": "LDP servers should use this predicate as the membership predicate if there is no obvious predicate from an application vocabulary to use.",
            "rdf_term": DCTERMS.conformsTo,
            "rdf_type": RDFS.Resource,
        },
        default=None,
    )
    constrainedBy: AnyHttpUrl | List[AnyHttpUrl] | None = Field(
        json_schema_extra={
            "default": None,
            "description": "Links a resource with constraints that the server requires requests like creation and update to conform to.",
            "rdf_term": DCTERMS.conformsTo,
            "rdf_type": "uri",
        },
        default=None,
    )


class NonRDFSource(Resource):
    """A Linked Data Platform Resource (LDPR) whose state is NOT represented as RDF."""


class RDFSource(Resource):
    """
    A Linked Data Platform Resource (LDPR) whose state is represented as RDF.
    """


class Container(RDFSource):
    """A Linked Data Platform RDF Source (LDP-RS) that also conforms to additional patterns and conventions for managing membership.
    Readers should refer to the specification defining this ontology for the list of behaviors associated with it.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "http://www.w3.org/ns/ldp#",
            "$namespace": str(LDP),
            "$IRI": LDP.Container,
            "$prefix": "ldp",
        },
    )

    hasMemberRelation: AnyHttpUrl | List[AnyHttpUrl] | None = Field(
        json_schema_extra={
            "default": None,
            "description": "Indicates which predicate is used in membership triples, and that the membership triple pattern is < membership-constant-URI , object-of-hasMemberRelation, member-URI >.",
            "rdf_term": LDP.hasMemberRelation,
            "rdf_type": RDF.Property,
        },
        default=None,
    )
    isMemberOfRelation: AnyHttpUrl | List[AnyHttpUrl] | None = Field(
        json_schema_extra={
            "default": None,
            "description": "Indicates which predicate is used in membership triples, and that the membership triple pattern is < member-URI , object-of-isMemberOfRelation, membership-constant-URI >.",
            "rdf_term": LDP.isMemberOfRelation,
            "rdf_type": RDF.Property,
        },
        default=None,
    )
    membershipResource: AnyHttpUrl | List[AnyHttpUrl] | None = Field(
        json_schema_extra={
            "default": None,
            "description": """Indicates the membership-constant-URI in a membership triple.
            Depending upon the membership triple pattern a container uses,
            as indicated by the presence of ldp:hasMemberRelation or ldp:isMemberOfRelation,
            the membership-constant-URI might occupy either the subject or object position in membership triples.""",
            "rdf_term": LDP.membershipResource,
            "rdf_type": RDFS.Resource,
        },
        default=None,
    )
    insertedContentRelation: AnyHttpUrl | List[AnyHttpUrl] | None = Field(
        json_schema_extra={
            "default": None,
            "description": "Indicates which triple in a creation request should be used as the member-URI value in the membership triple added when the creation request is successful.",
            "rdf_term": LDP.insertedContentRelation,
            "rdf_type": RDF.Property,
        },
        default=None,
    )
    contains: AnyHttpUrl | List[AnyHttpUrl] | None = Field(
        json_schema_extra={
            "default": None,
            "description": "Links a container with resources created through the container.",
            "rdf_term": LDP.contains,
            "rdf_type": RDFS.Resource,
        },
        default=None,
    )


class BasicContainer(Container):
    """An LDPC that uses a predefined predicate to simply link to its contained resources."""

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "http://www.w3.org/ns/ldp#",
            "$namespace": str(LDP),
            "$IRI": LDP.BasicContainer,
            "$prefix": "ldp",
        },
    )


class DirectContainer(Container):
    """An LDPC that is similar to a LDP-DC but it allows an indirection with the ability to list as member a resource, such as a URI representing a real-world object, that is different from the resource that is created"""

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "http://www.w3.org/ns/ldp#",
            "$namespace": str(LDP),
            "$IRI": LDP.DirectContainer,
            "$prefix": "ldp",
        },
    )


class IndirectContainer(Container):
    """An LDPC that has the flexibility of choosing what form the membership triples take."""

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "http://www.w3.org/ns/ldp#",
            "$namespace": str(LDP),
            "$IRI": LDP.IndirectContainer,
            "$prefix": "ldp",
        },
    )


class MemberSubject(Resource):
    """Used to indicate default and typical behavior for ldp:insertedContentRelation, where the member-URI value in the membership triple added when a creation request is successful is the URI assigned to the newly created resource."""


class PreferContainment(Resource):
    """URI identifying a LDPC's containment triples, for example to allow clients to express interest in receiving them."""


class PreferMembership(Resource):
    """URI identifying a LDPC's membership triples, for example to allow clients to express interest in receiving them."""


class PreferMinimalContainer(Resource):
    """URI identifying the subset of a LDPC's triples present in an empty LDPC, for example to allow clients to express interest in receiving them. Currently this excludes containment and membership triples, but in the future other exclusions might be added. This definition is written to automatically exclude those new classes of triples."""


class Page(Resource):
    """URI signifying that the resource is an in-sequence page resource, as defined by LDP Paging. Typically used on Link rel='type' response headers."""

    pageSortCriteria: Union[AnyHttpUrl | List[AnyHttpUrl]] = Field(
        json_schema_extra={
            "default": None,
            "description": "Links a container with resources created through the container.",
            "rdf_term": LDP.pageSortCriteria,
            "rdf_type": RDF.List,
        }
    )


class PageSortCriterion(Resource):
    """Element in the list of sorting criteria used by the server to assign container members to pages."""
