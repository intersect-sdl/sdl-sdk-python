# Copyright 2024 ORNL
#

from rdflib import URIRef
from rdflib.namespace import DefinedNamespace, Namespace


class FDPO(DefinedNamespace):
    """Extends DCAT namespace with properties added in v3"""

    # http://www.w3.org/2002/07/owl#ObjectProperty
    repositoryIdentifier: URIRef

    # http://www.w3.org/2002/07/owl#Class
    MetadataService: URIRef
    FAIRDataPoint: URIRef

    _NS = Namespace("https://w3id.org/fdp/fdp-o#")
