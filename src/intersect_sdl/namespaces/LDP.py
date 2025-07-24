# Copyright 2024 ORNL
#

from rdflib import URIRef
from rdflib.namespace import DefinedNamespace, Namespace


class LDP(DefinedNamespace):
    """
    Namespace for LDP Vocabulary

    ADMS, the Asset Description Metadata Schema, is a vocabulary for describing semantic assets (or just 'Assets'),
    defined as highly reusable metadata (e.g. XML schemata, generic data models) and reference data (e.g. code lists,
    taxonomies, dictionaries, vocabularies).

    Generated based on https://www.w3.org/ns/ldp#
    Date: 2024-02-26 05
    """

    # http://www.w3.org/2002/07/owl#ObjectProperty
    member: URIRef
    constrainedBy: URIRef
    hasMemberRelation: URIRef
    isMemberOfRelation: URIRef
    membershipResource: URIRef
    insertedContentRelation: URIRef
    contains: URIRef
    pageSortCriteria: URIRef
    pageSortPredicate: URIRef
    pageSortOrder: URIRef
    pageSortCollation: URIRef
    pageSequence: URIRef
    inbox: URIRef

    # http://www.w3.org/2002/07/owl#Class
    Resource: URIRef
    RDFSource: URIRef
    Container: URIRef
    BasicContainer: URIRef
    DirectContainer: URIRef
    IndirectContainer: URIRef
    NonRDFSource: URIRef
    MemberSubject: URIRef
    PreferContainment: URIRef
    PreferMembership: URIRef
    PreferMinimalContainer: URIRef
    Page: URIRef
    PageSortCriterion: URIRef

    _NS = Namespace("http://www.w3.org/ns/ldp#")


__all__ = ["LDP"]
